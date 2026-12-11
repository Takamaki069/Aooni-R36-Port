#!/bin/bash
# Ao Oni (English) — mkxp-z for R36S / dArkOSen
# SELECT + START to quit

if [ -d "/roms2/ports" ] && { [ -f "/roms2/ports/AoOni.sh" ] || [ -d "/roms2/ports/aooni" ]; }; then
  PORTS_ROOT="/roms2/ports"
elif [ -d "/roms/ports" ]; then
  PORTS_ROOT="/roms/ports"
else
  PORTS_ROOT="$(cd "$(dirname "$0")" && pwd)"
fi

DIR="$PORTS_ROOT/aooni"
LOG="$DIR/mkxp-log.txt"

cd "$DIR" || exit 1

chmod +x ./mkxp-z 2>/dev/null

export LD_LIBRARY_PATH="$DIR:${LD_LIBRARY_PATH:-}"
export SDL_VIDEODRIVER=kmsdrm

[ -f "$DIR/debug.txt" ] && export MKXPZ_SDL_DEBUG=1

: > "$LOG"

./mkxp-z >> "$LOG" 2>&1 &
GAME_PID=$!

if command -v python3 >/dev/null 2>&1 && [ -f "$DIR/exitwatch.py" ]; then
  python3 "$DIR/exitwatch.py" "$GAME_PID" &
fi

wait "$GAME_PID"
RET=$?

printf "\033c"
exit $RET
