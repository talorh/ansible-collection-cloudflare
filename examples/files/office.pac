function FindProxyForURL(url, host) {
  if (isPlainHostName(host) || dnsDomainIs(host, ".example.internal")) {
    return "DIRECT";
  }
  return "HTTPS abc123.proxy.cloudflare-gateway.com:443";
}
