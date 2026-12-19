#!/usr/bin/env python3
"""Minimal zero-dependency Python quickstart for SIIL Ostomy public remote MCP servers."""
import json
import urllib.request

ENDPOINTS = {
    "store": "https://mcp.siilostomy.com/mcp",
    "guides": "https://mcp.siilostomy.com/content-mcp/mcp",
}


def list_tools(url: str) -> list[str]:
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
        "User-Agent": "siil-ostomy-mcp-quickstart/1.0",
    }
    init_req = urllib.request.Request(
        url,
        data=json.dumps({
            "jsonrpc": "2.0",
            "id": 1,
            "method": "initialize",
            "params": {
                "protocolVersion": "2025-03-26",
                "capabilities": {},
                "clientInfo": {"name": "python-quickstart", "version": "1.0"},
            },
        }).encode("utf-8"),
        headers=headers,
        method="POST",
    )
    with urllib.request.urlopen(init_req, timeout=15) as r:
        sid = r.headers.get("mcp-session-id")
        r.read()
    if sid:
        headers["mcp-session-id"] = sid
    tl_req = urllib.request.Request(
        url,
        data=json.dumps({"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}}).encode("utf-8"),
        headers=headers,
        method="POST",
    )
    with urllib.request.urlopen(tl_req, timeout=15) as r:
        raw = r.read().decode("utf-8")
    if "data:" in raw and not raw.strip().startswith("{"):
        for ln in raw.splitlines():
            if ln.startswith("data:"):
                raw = ln[5:].strip()
                break
    return [t["name"] for t in json.loads(raw)["result"]["tools"]]


if __name__ == "__main__":
    for label, ep in ENDPOINTS.items():
        print(f"{label} ({ep}):", list_tools(ep))
