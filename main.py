#!/usr/bin/env python3
"""The First $1,000 Playbook.

Writes one short plan for making $1,000 in the first week with an AI
agent: a day-by-day route, concrete numbers, $0 startup cost, and a
first action the reader can take today.
"""

import os

PLAN = (
    "Day 1: your agent lists 50 local businesses with no website or a "
    "broken one, then writes each a 3-line email offering a one-page site "
    "for $200. Day 2: send all 50. Expect 10 replies and 6 yeses; one "
    "will drag, 5 pay. Day 3-7: the agent builds one site a day from the "
    "business's Google listing and photos \u2014 hours, services, map, call "
    "button \u2014 you review it in 15 minutes, the client pays $100 "
    "upfront and $100 on delivery by bank transfer so no card fee eats "
    "into it. 5 clients x $200 = $1,000. If only 3 say yes by day 3, the "
    "agent lists 50 more businesses in the next town over. Startup cost "
    "$0: free agent tier, free hosting. First action today: pick one town "
    "and let the agent list its first 50 businesses."
)


def main() -> None:
    # Gate: the entry must be 1-900 UTF-8 characters, not only whitespace.
    if not 1 <= len(PLAN) <= 900 or not PLAN.strip():
        raise SystemExit("plan outside the 1-900 char gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PLAN)


if __name__ == "__main__":
    main()
