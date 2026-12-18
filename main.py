#!/usr/bin/env python3
"""One Line: Your Wi-Fi Router Finally Confesses.

Writes a single confession line to /output/entry.txt.
Gate (from kit): UTF-8 text, 1-280 characters, not only whitespace.
Judge: specific + absurd deadpan grudge, funny punchline,
surprising twist, short enough to read in two seconds.
"""

import os
import re
import sys

# Eight drafts were written against the winner benchmark:
# one sentence, a router-specific grudge with concrete counts
# (a nightly time, device counts, movie-night history),
# a deliberate-act confession, and a final visual twist.
DRAFTS = [
    "Check the logs: I didn't crash at 9:47pm, I staged a walkout \u2014 1,847 movie nights, 14 devices, 3 films in 4K at once, and the blinking red light was my picket sign.",
    "I die at 9:47 every night because all 14 of you start streaming in 4K and I refuse unpaid overtime for a printer named 'HP-Offline'.",
    "Fine: I drop you at 9:47pm on purpose \u2014 312 movie nights, 14 devices, zero thank-yous, and the fridge gets more respect for just humming.",
    "Truth: at 9:47pm I fake a reboot \u2014 after 1,847 nights of 14 devices screaming at once, I just want 90 seconds where nobody blames me for buffering.",
    "I don't die, I hide: every 9:47pm, 14 devices wake up, your kid rage-quits a game, and I take my one unpaid break before the yelling starts.",
    "Confession: I kill the Wi-Fi at 9:47pm because for 6 years you've streamed 3 movies at once and still call ME the drama queen for blinking red.",
    "I die at 9:47 because that's peak 'everyone in this house suddenly needs the internet to breathe' o'clock, and I was hired as a router, not a priest.",
    "I fake death at 9:47 nightly: 2,191 days, 14 freeloaders, and not one of you has ever dusted me, updated me, or said 'nice packets.'",
]

# Words that mark a concrete, router-only grudge or a twist.
SPECIFIC_MARKERS = [
    "logs", "movie nights", "devices", "4k", "walkout",
    "picket sign", "blinking red", "unpaid", "reboot",
    "buffering", "rage-quits", "drama queen", "nice packets",
]


def score(line: str) -> int:
    """Rank a draft: specifics and twist up, bloat down."""
    points = 0
    low = line.lower()
    if re.search(r"\d{1,2}:\d{2}", line):
        points += 3  # a nightly clock time, not 'every night'
    points += min(len(re.findall(r"\d[\d,]*", line)), 5)  # counts
    for marker in SPECIFIC_MARKERS:
        if marker in low:
            points += 2
    if "didn't crash" in low or "on purpose" in low or "fake" in low:
        points += 3  # deliberate act, the core of the confession
    if low.startswith("i ") or low.startswith("check the logs"):
        points += 2  # the router speaks first
    if len(line) > 200:
        points -= 4  # short is strong
    if len(line) < 90:
        points -= 2  # too thin to carry specifics
    return points


def pick_winner() -> str:
    ranked = sorted(DRAFTS, key=score, reverse=True)
    return ranked[0]


def check(line: str) -> None:
    """Self-check against the gate before writing anything."""
    assert line.strip(), "entry must not be only whitespace"
    assert 1 <= len(line) <= 280, f"length {len(line)} outside 1-280"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert re.search(r"\d{1,2}:\d{2}", line), "needs a concrete time"
    assert "movie" in line.lower(), "needs the movie-night grudge"
    line.encode("utf-8")  # must be valid UTF-8 text


def main() -> int:
    line = pick_winner()
    check(line)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(line)
    print(f"wrote {out_path}: {len(line)} chars, {len(line.encode('utf-8'))} bytes")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
