#!/usr/bin/env python3
"""Measure pacing and dark-card detectors on a rendered episode.

Usage: python3 edit_metrics.py <video> [--max-seconds N]

Reports, with no third-party packages (needs ffmpeg on PATH):
  - picture changes in the first 90 s and per minute (scene score > 0.12 at 5 fps)
  - share of runtime on dark full-frame cards (more than 55% of pixels near black)
  - the longest dark-card hold and every stretch of 45 s or more with no picture change

These are detectors, not taste. Open the flagged timestamps and look.
"""
import subprocess
import sys

W, H = 64, 36


def picture_changes(path, limit):
    cmd = ["ffmpeg", "-v", "error"]
    if limit:
        cmd += ["-t", str(limit)]
    cmd += ["-i", path, "-an", "-vf",
            "fps=5,scale=160:90,select='gt(scene,0.12)',metadata=print:file=-",
            "-f", "null", "-"]
    out = subprocess.run(cmd, capture_output=True, text=True, check=True).stdout
    return [float(tok.split(":")[1]) for line in out.splitlines()
            for tok in line.split() if tok.startswith("pts_time:")]


def dark_flags(path, limit):
    cmd = ["ffmpeg", "-v", "error"]
    if limit:
        cmd += ["-t", str(limit)]
    cmd += ["-i", path, "-an", "-vf", f"fps=1,scale={W}:{H},format=gray",
            "-f", "rawvideo", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    size = W * H
    flags = []
    for i in range(0, len(raw) - size + 1, size):
        frame = raw[i:i + size]
        flags.append(sum(1 for px in frame if px < 30) / size > 0.55)
    return flags


def stamp(sec):
    return f"{int(sec) // 60}:{int(sec) % 60:02d}"


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    path = sys.argv[1]
    limit = int(sys.argv[3]) if len(sys.argv) > 3 and sys.argv[2] == "--max-seconds" else None

    cuts = picture_changes(path, limit)
    dark = dark_flags(path, limit)
    total = len(dark)
    if total == 0:
        sys.exit("No frames decoded.")

    per_min = {}
    for t in cuts:
        per_min[int(t // 60)] = per_min.get(int(t // 60), 0) + 1
    minutes = range(total // 60 + 1)
    print(f"duration measured: {stamp(total)}")
    print(f"picture changes, first 90 s: {sum(1 for t in cuts if t < 90)}")
    print("picture changes per minute: " + " ".join(str(per_min.get(m, 0)) for m in minutes))

    dark_total = sum(dark)
    longest, run, start, longest_at = 0, 0, 0, 0
    for i, flag in enumerate(dark + [False]):
        if flag:
            if run == 0:
                start = i
            run += 1
        else:
            if run > longest:
                longest, longest_at = run, start
            run = 0
    print(f"dark full-frame cards: {dark_total}s = {100 * dark_total / total:.0f}% of runtime; "
          f"longest hold {longest}s at {stamp(longest_at)}")

    edges = [0.0] + cuts + [float(total)]
    static = [(a, b - a) for a, b in zip(edges, edges[1:]) if b - a >= 45]
    print(f"stretches of 45 s+ with no picture change: {len(static)}")
    for a, length in static:
        print(f"  {stamp(a)}  {length:.0f}s")


if __name__ == "__main__":
    main()
