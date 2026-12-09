import json, os, urllib.request, urllib.parse, base64, time

DIR = os.path.dirname(os.path.abspath(__file__))
CONFIG_PATH = os.path.join(DIR, "config.json")
STATE_PATH = os.path.join(DIR, "state.json")

def load_config():
    with open(CONFIG_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def load_state():
    if not os.path.exists(STATE_PATH):
        return {}
    with open(STATE_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def save_state(state):
    with open(STATE_PATH, "w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False, indent=2)

CFG = load_config()

def tg_api(method, params=None, timeout=60):
    token = CFG["bot_token"]
    url = f"https://api.telegram.org/bot{token}/{method}"
    if params is None:
        params = {}
    data = urllib.parse.urlencode(params).encode()
    req = urllib.request.Request(url, data=data, method="POST")
    with urllib.request.urlopen(req, timeout=timeout) as r:
        res = json.loads(r.read().decode("utf-8"))
    if not res.get("ok"):
        raise RuntimeError(f"Telegram {method} failed: {res}")
    return res["result"]

def tg_send_message(chat_id, text, parse_mode=None):
    # split into 4096 chunks
    chunks = []
    for i in range(0, len(text), 4000):
        chunks.append(text[i:i+4000])
    if not chunks:
        chunks = [""]
    for c in chunks:
        params = {"chat_id": chat_id, "text": c}
        if parse_mode:
            params["parse_mode"] = parse_mode
        tg_api("sendMessage", params)

def opencode_auth_header():
    user = CFG.get("opencode_user", "opencode")
    pw = CFG["opencode_password"]
    pair = f"{user}:{pw}"
    return "Basic " + base64.b64encode(pair.encode()).decode()

def opencode_request(method, path, data=None, timeout=120):
    base = CFG["opencode_base_url"].rstrip("/")
    url = base + path
    headers = {"Authorization": opencode_auth_header()}
    body = None
    if data is not None:
        body = json.dumps(data).encode("utf-8")
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=body, headers=headers, method=method)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        raw = r.read().decode("utf-8")
        if not raw:
            return None
        return json.loads(raw)

def create_session():
    data = {"agent": CFG["agent"]}
    res = opencode_request("POST", "/api/session", data)
    return res["data"]["id"]

def send_prompt(session_id, text):
    res = opencode_request("POST", f"/api/session/{session_id}/prompt", {"text": text})
    return res

def wait_idle(session_id, timeout=300):
    try:
        opencode_request("POST", f"/api/experimental/session/{session_id}/wait", None, timeout=timeout)
    except Exception:
        pass

def wait_for_reply(session_id, previous_ids=None, timeout=180):
    previous_ids = set(previous_ids or [])
    deadline = time.time() + timeout
    while time.time() < deadline:
        try:
            msgs = get_messages(session_id)
        except Exception:
            time.sleep(1)
            continue
        for m in msgs:
            if m.get("type") != "assistant":
                continue
            if m.get("id") in previous_ids:
                continue
            parts = m.get("content", [])
            texts = [p.get("text", "") for p in parts if isinstance(p, dict) and p.get("type") == "text" and p.get("text")]
            if texts:
                return "\n".join(texts).strip()
        # also stop if idle after previous count
        time.sleep(1)
    return ""

def get_messages(session_id):
    res = opencode_request("GET", f"/api/session/{session_id}/message")
    return res.get("data", [])

def extract_assistant_text(messages):
    # messages are newest-first; pick the first assistant message that has text content
    for m in messages:
        if m.get("type") != "assistant":
            continue
        parts = m.get("content", [])
        texts = []
        for p in parts:
            if isinstance(p, dict) and p.get("type") == "text" and p.get("text"):
                texts.append(p.get("text", ""))
        if texts:
            return "\n".join(texts).strip()
    return ""