"""Run a live website check on ArabyHost's public MCP server. Standard library only.

    python check.py check_ssl example.com
    python check.py check_dns example.com MX
"""
import json
import sys
import urllib.request

URL = "https://panel.arabyhost.com/mcp/website-checks"


def call(tool, arguments):
    body = {"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": tool, "arguments": arguments}}
    request = urllib.request.Request(
        URL,
        data=json.dumps(body).encode(),
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
            "User-Agent": "website-checks-example",
        },
    )
    with urllib.request.urlopen(request, timeout=90) as response:
        text = response.read().decode()
    return json.loads(text[text.index("{"):])["result"]


if __name__ == "__main__":
    tool = sys.argv[1] if len(sys.argv) > 1 else "check_uptime"
    arguments = {"site": sys.argv[2] if len(sys.argv) > 2 else "example.com"}
    if len(sys.argv) > 3:
        arguments["type"] = sys.argv[3]
    result = call(tool, arguments)
    if result.get("isError"):
        sys.exit(result["content"][0]["text"])
    print(json.dumps(result.get("structuredContent", result), indent=2, ensure_ascii=False))
