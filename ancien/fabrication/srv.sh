#!/bin/bash
for a in "8765 /home/claude/training" "8766 /home/claude/training" "8767 /tmp/s2"; do set -- $a "$@"; (cd $2 && exec python3 -m http.server $1) >/dev/null 2>&1 </dev/null & shift 2; done
sleep 1
"$@" 2>&1 | grep -v "agent-proxy\|fonts.goog\|allowed\|Allowed\|README\|host you\|Don't\|^- "
kill $(jobs -p) 2>/dev/null
