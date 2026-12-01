#!/bin/bash
# simulator.sh <App.app> <result folder>: runs the self-test build in a new iPhone simulator. Fails unless every check
# passed and the test got to its end.
set -euo pipefail
APP=$1; OUT=$2; ID=com.shihanzi.app; LOG=$OUT/console.log
mkdir -p "$OUT"; : > "$LOG"
TYPE=$(xcrun simctl list devicetypes -j | python3 -c "import json,sys; t=[d for d in json.load(sys.stdin)['devicetypes'] if d['name'].startswith('iPhone') and 'Pro' in d['name'] and 'Max' not in d['name']]; print(t[-1]['identifier'])")
RUNTIME=$(xcrun simctl list runtimes -j | python3 -c "import json,sys; r=[x for x in json.load(sys.stdin)['runtimes'] if x['isAvailable'] and x['identifier'].split('.')[-1].startswith('iOS')]; print(r[-1]['identifier'])")
echo "$TYPE on $RUNTIME"
SIM=$(xcrun simctl create shihanzi "$TYPE" "$RUNTIME")
xcrun simctl bootstatus "$SIM" -b > /dev/null
xcrun simctl install "$SIM" "$APP"
xcrun simctl launch --console-pty --terminate-running-process "$SIM" "$ID" > "$LOG" 2>&1 &
seen=0
for _ in $(seq 1 240); do   # at most 4 minutes
  while IFS= read -r name; do
    xcrun simctl io "$SIM" screenshot "$OUT/$name.png" > /dev/null 2>&1; seen=$((seen + 1)); echo "screenshot $name"
  done < <(grep -oE 'SHOT [0-9a-z-]+' "$LOG" | awk '{print $2}' | tail -n +$((seen + 1)))
  grep -q '"done":true' "$LOG" && break
  sleep 1
done
xcrun simctl io "$SIM" screenshot "$OUT/last.png" > /dev/null 2>&1 || true
xcrun simctl shutdown "$SIM" || true
grep -o 'SELFTEST {.*' "$LOG" || true
grep -q '"done":true' "$LOG" || { echo "The self-test didn't finish. Last lines:"; tail -40 "$LOG"; exit 1; }
! grep -q 'SELFTEST.*FAILED' "$LOG" || { echo "Some checks failed"; exit 1; }
