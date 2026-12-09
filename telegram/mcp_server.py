#!/usr/bin/env python3
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

def send_json(obj):
    sys.stdout.write(json.dumps(obj) + "\n")
    sys.stdout.flush()

def handle_request(req):
    method = req.get("method")
    rid = req.get("id")
    params = req.get("params") or {}
    if method == "initialize":
        result = {
            "protocolVersion": "2024-11-05",
            "capabilities": {"tools": {}},
            "serverInfo": {"name": "telegram-mcp", "version": "1.0.0"},
        }
        return {"jsonrpc": "2.0", "id": rid, "result": result}
    if method == "notifications/initialized":
        return None
    if method == "tools/list":
        tools = [
            {
                "name": "telegram_send_message",
                "description": "Send a text message to a Telegram chat.",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "chat_id": {"type": ["integer", "string"], "description": "Telegram chat id. Defaults to configured default_chat_id."},
                        "text": {"type": "string", "description": "Message text."},
                    },
                    "required": ["text"],
                },
            },
            {
                "name": "telegram_get_updates",
                "description": "Get recent Telegram updates (inbound messages).",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "limit": {"type": "integer", "description": "Max updates to return."},
                    },
                },
            },
            {
                "name": "telegram_send_photo",
                "description": "Send a photo (by URL) to a Telegram chat.",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "chat_id": {"type": ["integer", "string"]},
                        "photo_url": {"type": "string"},
                        "caption": {"type": "string"},
                    },
                    "required": ["photo_url"],
                },
            },
        ]
        return {"jsonrpc": "2.0", "id": rid, "result": {"tools": tools}}
    if method == "tools/call":
        name = params.get("name")
        args = params.get("arguments") or {}
        try:
            if name == "telegram_send_message":
                chat_id = args.get("chat_id")
                if chat_id is None:
                    chat_id = CFG.get("default_chat_id")
                if chat_id is None:
                    raise RuntimeError("chat_id not provided and default_chat_id not set")
                tg_send_message(chat_id, args.get("text", ""))
                return {"jsonrpc": "2.0", "id": rid, "result": {"content": [{"type": "text", "text": "Sent."}]}}
            if name == "telegram_get_updates":
                limit = args.get("limit", 10)
                state = load_state()
                offset = state.get("mcp_offset")
                p = {"limit": limit}
                if offset is not None:
                    p["offset"] = offset
                res = tg_api("getUpdates", p)
                if res:
                    state["mcp_offset"] = res[-1]["update_id"] + 1
                    save_state(state)
                return {"jsonrpc": "2.0", "id": rid, "result": {"content": [{"type": "text", "text": json.dumps(res, ensure_ascii=False)}]}}
            if name == "telegram_send_photo":
                chat_id = args.get("chat_id")
                if chat_id is None:
                    chat_id = CFG.get("default_chat_id")
                if chat_id is None:
                    raise RuntimeError("chat_id not provided and default_chat_id not set")
                params = {"chat_id": chat_id, "photo": args["photo_url"]}
                if args.get("caption"):
                    params["caption"] = args["caption"]
                tg_api("sendPhoto", params)
                return {"jsonrpc": "2.0", "id": rid, "result": {"content": [{"type": "text", "text": "Photo sent."}]}}
            return {"jsonrpc": "2.0", "id": rid, "error": {"code": -32601, "message": f"Unknown tool {name}"}}
        except Exception as e:
            return {"jsonrpc": "2.0", "id": rid, "result": {"content": [{"type": "text", "text": f"Error: {e}"}], "isError": True}}
    # unknown method
    if rid is not None:
        return {"jsonrpc": "2.0", "id": rid, "error": {"code": -32601, "message": f"Method not found: {method}"}}
    return None

def main():
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except Exception:
            continue
        resp = handle_request(req)
        if resp is not None:
            send_json(resp)

if __name__ == "__main__":
    main()