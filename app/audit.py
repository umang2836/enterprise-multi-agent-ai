import json
from pathlib import Path
from datetime import datetime,timezone
Path("audit_logs").mkdir(exist_ok=True)
def write_event(event):
    e=dict(event);e["timestamp_utc"]=datetime.now(timezone.utc).isoformat()
    with open("audit_logs/events.jsonl","a",encoding="utf-8") as f:f.write(json.dumps(e,ensure_ascii=False)+"\n")
