"""Turn API descriptions into plain Ansible documentation text."""

from __future__ import annotations

import re

ACRONYMS = {
    "Acl": "ACL", "Ai": "AI", "Api": "API", "Asn": "ASN", "Bgp": "BGP", "Ca": "CA", "Casb": "CASB", "Cidr": "CIDR",
    "Cname": "CNAME", "Cors": "CORS", "Csr": "CSR", "Ct": "CT", "Cws": "CWS", "D1": "D1", "Dcv": "DCV", "Dlp": "DLP",
    "Dns": "DNS", "Gre": "GRE", "Html": "HTML", "Http": "HTTP", "Https": "HTTPS", "Id": "ID", "Ids": "IDs", "Idp": "IdP",
    "Ip": "IP", "Ips": "IPs", "Ipsec": "IPsec", "Ipv4": "IPv4", "Ipv6": "IPv6", "Json": "JSON", "Jwt": "JWT", "Kv": "KV",
    "Lan": "LAN", "Mfa": "MFA", "Mtls": "mTLS", "Mtu": "MTU", "Oauth": "OAuth", "Oidc": "OIDC", "Pem": "PEM", "Psk": "PSK",
    "R2": "R2", "Saml": "SAML", "Scim": "SCIM", "Sfu": "SFU", "Sni": "SNI", "Sql": "SQL", "Ssl": "SSL", "Sso": "SSO",
    "Tcp": "TCP", "Tls": "TLS", "Tsig": "TSIG", "Ttl": "TTL", "Udp": "UDP", "Ui": "UI", "Uri": "URI", "Url": "URL",
    "Uuid": "UUID", "Vlan": "VLAN", "Waf": "WAF", "Wan": "WAN", "Warp": "WARP", "Xss": "XSS",
}  # fmt: skip
NOT_ANSIBLE = re.compile(
    r"terraform|tfstate|\bHCL\b|write-only and is never|plan-time|\bprovider block\b", re.IGNORECASE
)
AVAILABLE = re.compile(r"\s*Available values:.*?(?:\.(?=\s|$)|$)", re.DOTALL)
MARKDOWN_LINK = re.compile(r"\[([^\]]+)\]\((https?://[^)\s]+|/[^)\s]*)\)")
BARE_URL = re.compile(r"(?<![(\w,\"'])(https?://[^\s)<>\"'`]+[^\s)<>\"'`.,;:])")
PLAIN_QUOTES = str.maketrans({"\u2018": "'", "\u2019": "'", "\u201c": '"', "\u201d": '"'})
MARKUP = re.compile(r"\b(?:[OVCE]\([\w.=\[\]-]{2,}\)|M\(\w+\.\w+\.\w+\))")
CODE = re.compile(r"``?([^`\n]+)``?")


def words(name: str) -> str:
    """Spell out an option name: zone_id becomes zone ID."""
    return " ".join(ACRONYMS.get(w.capitalize(), w) for w in name.split("_") if w)


def _markup(text: str) -> str:
    text = re.sub(r"\*\*([^*\n]+)\*\*|__([^_\n]+)__", lambda m: m.group(1) or m.group(2), text)
    held: list[str] = []

    def hold(value: str) -> str:
        held.append(value)
        return f"\x00{len(held) - 1}\x00"

    def code(match):
        inner = match.group(1).strip()
        if not inner:
            return ""
        return hold(f"V({inner})" if not set("()\\") & set(inner) else f'"{inner}"')

    def link(match):
        label, url = match.group(1).replace("`", ""), match.group(2)
        url = "https://developers.cloudflare.com" + url if url.startswith("/") else url
        return hold(f"L({label.replace(',', '')}, {url})")

    text = MARKUP.sub(lambda m: hold(m.group(0)), text)
    text = MARKDOWN_LINK.sub(link, text)
    text = CODE.sub(code, text)
    text = BARE_URL.sub(lambda m: hold(f"U({m.group(1)})"), text)
    text = re.sub(r"\b([A-Z])\(", r"\1 (", text)
    for _pass in range(3):
        text = re.sub(r"\x00(\d+)\x00", lambda m: held[int(m.group(1))], text)
    return text


def paragraphs(text: str) -> list[str]:
    """Return a description as documentation lines: sentences joined, bullets kept apart."""
    text = AVAILABLE.sub("", (text or "").translate(PLAIN_QUOTES)).replace("\r", "")
    text = re.sub(r"<br\s*/?>", "\n", text)
    text = re.sub(r"</?\w+>", "", text)
    out: list[str] = []
    for block in re.split(r"\n\s*\n|\n(?=\s*(?:[-*•]|\d+\.|#)\s)", text):
        bullet = re.match(r"\s*(?:[-*•]|#+)\s+", block)
        block = " ".join(block[bullet.end() :].split() if bullet else block.split())
        kept = [s for s in re.split(r"(?<=[.!?])\s+(?=[A-Z`\"(\[])", block) if s and not NOT_ANSIBLE.search(s)]
        line = _markup(" ".join(kept)).strip()
        if not line or line in ("-", "*"):
            continue
        if not re.match(r"[A-Z]\(", line):
            line = line[0].upper() + line[1:]
        if line[-1] not in ".:!?":
            line += "."
        out.append(line)
    return out


def describe(name: str, text: str, limits: dict, elements: str | None) -> list[str]:
    """Return the documentation lines for one option or return value."""
    lines = paragraphs(text)
    if not lines:
        lines = [f"The {words(name)}."]
    low, high = limits.get("min"), limits.get("max")
    written = " ".join(lines)
    if limits.get("length"):
        unit = "items" if elements else "characters"
        if low is not None and high is not None and str(high) not in written:
            lines.append(f"Between {low} and {high} {unit}.")
        elif high is not None and str(high) not in written:
            lines.append(f"At most {high} {unit}.")
    elif low is not None and high is not None and str(high) not in written:
        lines.append(f"Between {low} and {high}.")
    return lines
