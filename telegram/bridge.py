#!/usr/bin/env python3
import time, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

STATE = load_state()
OFFSET = STATE.get("offset")
CHAT_SESSIONS = STATE.get("chat_sessions", {})

def is_allowed(chat_id):
    allowed = CFG.get("allowed_chat_ids") or []
    if not allowed:
        return True
    return chat_id in allowed

def get_session(chat_id):
    sid = CHAT_SESSIONS.get(str(chat_id))
    if sid:
        return sid
    sid = create_session()
    CHAT_SESSIONS[str(chat_id)] = sid
    persist()
    return sid

def persist():
    save_state({"offset": OFFSET, "chat_sessions": CHAT_SESSIONS})

def handle_message(msg):
    global OFFSET
    chat = msg.get("chat", {})
    chat_id = chat.get("id")
    if chat_id is None:
        return
    if not is_allowed(chat_id):
        tg_send_message(chat_id, "Access denied.")
        return
    text = msg.get("text") or msg.get("caption") or ""
    if not text.strip():
        tg_send_message(chat_id, "Send text please.")
        return
    # commands
    if text.strip() == "/start":
        tg_send_message(chat_id, "Hi! I'm your personal assistant orchestrator. Send any request.")
        return
    if text.strip() == "/reset":
        CHAT_SESSIONS.pop(str(chat_id), None)
        persist()
        tg_send_message(chat_id, "Session reset.")
        return
    sid = get_session(chat_id)
    try:
        prev_ids = {m.get("id") for m in get_messages(sid)}
        send_prompt(sid, text)
        wait_idle(sid, timeout=CFG.get("poll_timeout", 30) * 10)
        reply = wait_for_reply(sid, prev_ids, timeout=CFG.get("poll_timeout", 30) * 10)
        if not reply:
            # fallback
            msgs = get_messages(sid)
            reply = extract_assistant_text(msgs)
        if not reply:
            reply = "(no response)"
        tg_send_message(chat_id, reply)
    except Exception as e:
        tg_send_message(chat_id, f"Error: {e}")

def main():
    global OFFSET
    print("Bridge started. Polling Telegram...")
    while True:
        try:
            params = {"timeout": CFG.get("poll_timeout", 30)}
            if OFFSET is not None:
                params["offset"] = OFFSET
            updates = tg_api("getUpdates", params, timeout=CFG.get("poll_timeout", 30) + 10)
            for u in updates:
                OFFSET = u["update_id"] + 1
                persist()
                message = u.get("message") or u.get("edited_message")
                if message:
                    handle_message(message)
        except KeyboardInterrupt:
            print("Stopping.")
            break
        except Exception as e:
            print("Poll error:", e)
            time.sleep(3)

if __name__ == "__main__":
    main()