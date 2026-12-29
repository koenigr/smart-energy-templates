#!/usr/bin/env python3
"""Print simulated smart-meter power readings as JSON lines."""

import json
import random
import time
from datetime import datetime, timezone


seq = 0
while True:
    reading = {
        "ts": datetime.now(timezone.utc).isoformat(),
        "value": round(max(0, random.gauss(450, 80)), 1),
        "unit": "W",
        "seq": seq,
    }
    print(json.dumps(reading), flush=True)
    seq += 1
    time.sleep(1)
