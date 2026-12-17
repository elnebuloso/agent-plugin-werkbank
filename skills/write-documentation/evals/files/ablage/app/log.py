"""One JSON object per line on stdout. Field names are read by IT-Security; do not rename."""
import json
import sys
from datetime import datetime, timezone


def event(action, outcome, *, user=None, ip=None, agent=None, level="info", **extra):
    line = {
        "ts": datetime.now(timezone.utc).isoformat(timespec="milliseconds"),
        "level": level,
        "action": action,
        "outcome": outcome,
        "user": user,
        "src_ip": ip,
        "user_agent": agent,
        **extra,
    }
    print(json.dumps(line), file=sys.stdout, flush=True)
    return line
