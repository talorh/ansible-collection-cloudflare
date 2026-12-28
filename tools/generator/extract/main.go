// Command extract reads the sources of Cloudflare's resource definitions and Go SDK and
// prints the facts the module generator needs as JSON. It only parses: nothing is
// built or run, so it needs no provider dependencies.
//
//	go run . -provider <checkout> -sdk <checkout> > facts.json
package main

import (
	"bytes"
	"encoding/json"
	"flag"
	"fmt"
	"go/ast"
	"go/parser"
	"go/printer"
	"go/token"
	"log"
	"os"
	"path/filepath"
	"sort"
	"strconv"
	"strings"
)

type object = map[string]any

type field struct {
	Name string `json:"name"`
	Type string `json:"type"`
	Tag  string `json:"tag,omitempty"`
}

type call struct {
	Target string `json:"target"`
	Args   []any  `json:"args"`
}

type function struct {
	Calls []call   `json:"calls,omitempty"`
	Local []string `json:"local,omitempty"`
}

type service struct {
	Structs map[string][]field  `json:"structs"`
	Schema  any                 `json:"schema"`
	Funcs   map[string]function `json:"funcs"`
	Helpers object              `json:"helpers,omitempty"`
}

type method struct {
	HTTP   string   `json:"http"`
	Path   any      `json:"path"`
	Params []string `json:"params"`
	Paged  bool     `json:"paged,omitempty"`
}

type sdkService struct {
	Fields  map[string]string `json:"fields,omitempty"`
	Methods map[string]method `json:"methods,omitempty"`
}

var fset = token.NewFileSet()

func text(n ast.Node) string {
	var b bytes.Buffer
	if err := printer.Fprint(&b, fset, n); err != nil {
		log.Fatal(err)
	}
	return b.String()
}

// value turns a Go expression into plain JSON: literals become values, and calls
// and composite literals become objects that keep their type or function name.
func value(e ast.Expr) any {
	switch x := e.(type) {
	case *ast.BasicLit:
		switch x.Kind {
		case token.STRING:
			s, err := strconv.Unquote(x.Value)
			if err != nil {
				log.Fatalf("%s: %v", fset.Position(x.Pos()), err)
			}
			return s
		case token.INT, token.FLOAT:
			return json.Number(strings.ReplaceAll(x.Value, "_", ""))
		}
	case *ast.Ident:
		switch x.Name {
		case "true":
			return true
		case "false":
			return false
		case "nil":
			return nil
		}
		return object{"$id": x.Name}
	case *ast.SelectorExpr:
		if inner, ok := x.X.(*ast.CallExpr); ok {
			return object{"$sel": x.Sel.Name, "of": value(inner)}
		}
		if inner, ok := x.X.(*ast.CompositeLit); ok {
			return object{"$sel": x.Sel.Name, "of": value(inner)}
		}
		return object{"$id": text(x)}
	case *ast.UnaryExpr:
		if x.Op == token.AND {
			return value(x.X)
		}
		if x.Op == token.SUB {
			if n, ok := value(x.X).(json.Number); ok {
				return json.Number("-" + n.String())
			}
		}
	case *ast.ParenExpr:
		return value(x.X)
	case *ast.StarExpr:
		return value(x.X)
	case *ast.BinaryExpr:
		l, r := value(x.X), value(x.Y)
		if x.Op == token.ADD {
			ls, lok := l.(string)
			rs, rok := r.(string)
			if lok && rok {
				return ls + rs
			}
		}
		return object{"$op": x.Op.String(), "x": l, "y": r}
	case *ast.CallExpr:
		args := make([]any, 0, len(x.Args))
		for _, a := range x.Args {
			args = append(args, value(a))
		}
		if s, ok := x.Fun.(*ast.SelectorExpr); ok {
			switch s.X.(type) {
			case *ast.CallExpr, *ast.CompositeLit:
				return object{"$call": s.Sel.Name, "on": value(s.X), "args": args}
			}
		}
		return object{"$call": text(x.Fun), "args": args}
	case *ast.CompositeLit:
		name := ""
		if x.Type != nil {
			name = text(x.Type)
		}
		out := object{"$type": name}
		fields := object{}
		var items []any
		for _, el := range x.Elts {
			kv, ok := el.(*ast.KeyValueExpr)
			if !ok {
				items = append(items, value(el))
				continue
			}
			switch k := value(kv.Key).(type) {
			case string:
				fields[k] = value(kv.Value)
			case object:
				fields[fmt.Sprint(k["$id"])] = value(kv.Value)
			default:
				fields[fmt.Sprint(k)] = value(kv.Value)
			}
		}
		if len(fields) > 0 {
			out["fields"] = fields
		}
		if items != nil {
			out["items"] = items
		}
		return out
	case *ast.FuncLit:
		return object{"$func": text(x)}
	}
	return object{"$raw": text(e)}
}

func parseDir(dir string) []*ast.File {
	names, err := filepath.Glob(filepath.Join(dir, "*.go"))
	if err != nil {
		log.Fatal(err)
	}
	sort.Strings(names)
	var files []*ast.File
	for _, n := range names {
		if strings.HasSuffix(n, "_test.go") {
			continue
		}
		f, err := parser.ParseFile(fset, n, nil, parser.SkipObjectResolution)
		if err != nil {
			log.Fatal(err)
		}
		files = append(files, f)
	}
	return files
}

func structFields(s *ast.StructType) []field {
	out := []field{}
	for _, f := range s.Fields.List {
		tag := ""
		if f.Tag != nil {
			tag, _ = strconv.Unquote(f.Tag.Value)
		}
		if len(f.Names) == 0 {
			out = append(out, field{Type: text(f.Type), Tag: tag})
		}
		for _, n := range f.Names {
			out = append(out, field{Name: n.Name, Type: text(f.Type), Tag: tag})
		}
	}
	return out
}

func funcName(d *ast.FuncDecl) string {
	if d.Recv == nil || len(d.Recv.List) == 0 {
		return d.Name.Name
	}
	return strings.TrimPrefix(text(d.Recv.List[0].Type), "*") + "." + d.Name.Name
}

func returned(d *ast.FuncDecl) any {
	if d.Body == nil || len(d.Body.List) == 0 {
		return nil
	}
	r, ok := d.Body.List[len(d.Body.List)-1].(*ast.ReturnStmt)
	if !ok || len(r.Results) != 1 {
		return nil
	}
	return value(r.Results[0])
}

func paramNames(d *ast.FuncDecl) []string {
	out := []string{}
	for _, p := range d.Type.Params.List {
		for _, n := range p.Names {
			out = append(out, n.Name)
		}
	}
	return out
}

func isAttribute(d *ast.FuncDecl) bool {
	return d.Recv == nil && d.Type.Results != nil && len(d.Type.Results.List) == 1 &&
		strings.Contains(text(d.Type.Results.List[0].Type), "schema.")
}

func readService(dir string) *service {
	s := &service{Structs: map[string][]field{}, Funcs: map[string]function{}, Helpers: object{}}
	for _, f := range parseDir(dir) {
		for _, d := range f.Decls {
			switch x := d.(type) {
			case *ast.GenDecl:
				for _, sp := range x.Specs {
					switch y := sp.(type) {
					case *ast.TypeSpec:
						if st, ok := y.Type.(*ast.StructType); ok {
							s.Structs[y.Name.Name] = structFields(st)
						}
					case *ast.ValueSpec:
						for i, n := range y.Names {
							if i < len(y.Values) && n.Name != "_" {
								s.Helpers[n.Name] = value(y.Values[i])
							}
						}
					}
				}
			case *ast.FuncDecl:
				name := funcName(x)
				if name == "ResourceSchema" {
					s.Schema = returned(x)
					if s.Schema == nil {
						s.Schema = object{"$raw": text(x.Body)}
					}
				} else if isAttribute(x) && name != "DataSourceSchema" && name != "ListDataSourceSchema" {
					s.Helpers[name] = object{"$params": paramNames(x), "$return": returned(x)}
				}
				s.Funcs[name] = readFunc(x)
			}
		}
	}
	return s
}

func readFunc(d *ast.FuncDecl) function {
	var out function
	if d.Body == nil {
		return out
	}
	ast.Inspect(d.Body, func(n ast.Node) bool {
		c, ok := n.(*ast.CallExpr)
		if !ok {
			return true
		}
		target := text(c.Fun)
		if strings.Contains(target, "client.") && !strings.Contains(target, "\n") {
			k := call{Target: target, Args: []any{}}
			for _, a := range c.Args {
				k.Args = append(k.Args, value(a))
			}
			out.Calls = append(out.Calls, k)
		} else if !strings.Contains(target, "\n") {
			out.Local = append(out.Local, target)
		}
		return true
	})
	return out
}

func qualify(pkg, t string) string {
	t = strings.TrimPrefix(t, "*")
	if !strings.Contains(t, ".") {
		return pkg + "." + t
	}
	return t
}

func readSDK(root string) map[string]*sdkService {
	out := map[string]*sdkService{}
	get := func(k string) *sdkService {
		if out[k] == nil {
			out[k] = &sdkService{Fields: map[string]string{}, Methods: map[string]method{}}
		}
		return out[k]
	}
	dirs, _ := filepath.Glob(filepath.Join(root, "*"))
	for _, dir := range append([]string{root}, dirs...) {
		if st, err := os.Stat(dir); err != nil || !st.IsDir() {
			continue
		}
		for _, f := range parseDir(dir) {
			pkg := f.Name.Name
			for _, d := range f.Decls {
				switch x := d.(type) {
				case *ast.GenDecl:
					for _, sp := range x.Specs {
						t, ok := sp.(*ast.TypeSpec)
						if !ok || !(strings.HasSuffix(t.Name.Name, "Service") || t.Name.Name == "Client") {
							continue
						}
						if st, ok := t.Type.(*ast.StructType); ok {
							for _, fl := range structFields(st) {
								if strings.HasSuffix(fl.Type, "Service") {
									get(pkg + "." + t.Name.Name).Fields[fl.Name] = qualify(pkg, fl.Type)
								}
							}
						}
					}
				case *ast.FuncDecl:
					if x.Recv == nil || x.Body == nil {
						continue
					}
					recv := strings.TrimPrefix(text(x.Recv.List[0].Type), "*")
					if m, ok := readMethod(x); ok && strings.HasSuffix(recv, "Service") {
						get(pkg + "." + recv).Methods[x.Name.Name] = m
					}
				}
			}
		}
	}
	return out
}

func readMethod(d *ast.FuncDecl) (method, bool) {
	m := method{Params: paramNames(d)}
	if d.Type.Results != nil {
		for _, r := range d.Type.Results.List {
			m.Paged = m.Paged || strings.Contains(text(r.Type), "pagination.")
		}
	}
	var path any
	ast.Inspect(d.Body, func(n ast.Node) bool {
		switch x := n.(type) {
		case *ast.AssignStmt:
			if len(x.Lhs) == 1 && len(x.Rhs) == 1 && text(x.Lhs[0]) == "path" {
				path = value(x.Rhs[0])
			}
		case *ast.CallExpr:
			for _, a := range x.Args {
				if s, ok := a.(*ast.SelectorExpr); ok && strings.HasPrefix(text(s), "http.Method") {
					m.HTTP = strings.ToUpper(strings.TrimPrefix(text(s), "http.Method"))
				}
			}
		}
		return true
	})
	m.Path = path
	return m, m.HTTP != "" && path != nil
}

func main() {
	provider := flag.String("provider", "", "checkout of Cloudflare's resource definitions")
	sdk := flag.String("sdk", "", "cloudflare-go checkout")
	flag.Parse()
	if *provider == "" || *sdk == "" {
		flag.Usage()
		os.Exit(2)
	}
	services := map[string]*service{}
	dirs, err := filepath.Glob(filepath.Join(*provider, "internal/services/*"))
	if err != nil || len(dirs) == 0 {
		log.Fatalf("no services found under %s", *provider)
	}
	for _, d := range dirs {
		if _, err := os.Stat(filepath.Join(d, "resource.go")); err == nil {
			services[filepath.Base(d)] = readService(d)
		}
	}
	enc := json.NewEncoder(os.Stdout)
	enc.SetEscapeHTML(false)
	if err := enc.Encode(object{"resources": services, "sdk": readSDK(*sdk)}); err != nil {
		log.Fatal(err)
	}
}
