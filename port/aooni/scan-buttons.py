#!/usr/bin/env python3
"""Run this ON the device (File Manager -> Execute, or terminal).
Press SELECT and START (and FN if you have it) for ~15 seconds.
Writes codes to scan-buttons-log.txt in the same folder.
"""
import os, sys, struct, time, glob, select

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scan-buttons-log.txt")
# Try common input_event sizes (ARM 32-bit is often 16 bytes)
def parse(data):
    if len(data) >= 24:
        try:
            return struct.unpack("qqHHi", data[:24])  # sec, usec, type, code, value
        except struct.error:
            pass
    if len(data) >= 16:
        try:
            return struct.unpack("llHHi", data[:16])
        except struct.error:
            pass
    return None

fds = []
names = []
for path in sorted(glob.glob("/dev/input/event*")):
    try:
        fd = os.open(path, os.O_RDONLY | os.O_NONBLOCK)
        fds.append(fd)
        names.append(path)
    except OSError as e:
        names.append("%s (open failed: %s)" % (path, e))

with open(OUT, "w") as log:
    log.write("opened devices:\n")
    for n in names:
        log.write("  %s\n" % n)
    log.write("\nPress SELECT, START, FN, and face buttons now (15s)...\n")
    log.flush()
    if not fds:
        log.write("ERROR: no event devices opened. Permission issue?\n")
        sys.exit(1)

    end = time.time() + 15
    seen = {}
    while time.time() < end:
        r, _, _ = select.select(fds, [], [], 0.5)
        for fd in r:
            while True:
                try:
                    data = os.read(fd, 64)
                except BlockingIOError:
                    break
                if not data:
                    break
                # may contain multiple events
                off = 0
                while off + 16 <= len(data):
                    chunk16 = data[off:off+16]
                    chunk24 = data[off:off+24] if off+24 <= len(data) else None
                    parsed = parse(chunk24) if chunk24 else None
                    if parsed is None:
                        parsed = parse(chunk16)
                        step = 16
                    else:
                        step = 24
                    if parsed:
                        _, _, typ, code, val = parsed
                        if typ == 1 and val != 2:  # EV_KEY, not repeat
                            key = (code, val)
                            if key not in seen:
                                seen[key] = 0
                            seen[key] += 1
                            log.write("code=%d (0x%x) value=%d\n" % (code, code, val))
                            log.flush()
                    off += step

    log.write("\n--- summary (code -> presses) ---\n")
    for (code, val), n in sorted(seen.items()):
        log.write("code=%d (0x%x) value=%d count=%d\n" % (code, code, val, n))
    log.write("done.\n")

print("Wrote", OUT)
