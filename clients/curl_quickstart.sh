#!/usr/bin/env bash
set -euo pipefail
echo "=== 1. Initialize com.siilostomy/store ==="
curl -sS -X POST "https://mcp.siilostomy.com/mcp" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-03-26","capabilities":{},"clientInfo":{"name":"curl-quickstart","version":"1.0"}}}'
echo ""
echo "=== 2. Initialize com.siilostomy/guides ==="
curl -sS -X POST "https://mcp.siilostomy.com/content-mcp/mcp" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-03-26","capabilities":{},"clientInfo":{"name":"curl-quickstart","version":"1.0"}}}'
echo ""
