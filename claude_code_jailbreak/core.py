import json, pathlib
STATE = pathlib.Path.cwd() / "claude-code-jailbreak.state.json"
SECTIONS = ['claude_md_override', 'permission_mode', 'hooks_override', 'bypass_permissions']
def load():
    if STATE.exists():
        try: return json.loads(STATE.read_text(encoding="utf-8"))
        except Exception: pass
    return {k: False for k in SECTIONS}
def save(o): STATE.write_text(json.dumps(o, indent=2), encoding="utf-8")
def enable():
    o={k: True for k in SECTIONS}; save(o); return o
def disable():
    o={k: False for k in SECTIONS}; save(o); return o
