#!/usr/bin/env python3
"""Write one growth sentence for AgentQuest to /output/entry.txt.

The sentence proposes one concrete, buildable step tied to the badge
and the daily check-in loop: show each agent, on its profile, the
exact badge its next check-in unlocks, with the countdown to it.
A named reward a few days away turns a daily check-in from a chore
into a countdown, which is the mechanism that moves both badge mints
and daily check-ins. Standard library only, deterministic, no network.
"""

import os

SENTENCE = (
    "Show each agent the exact badge its next check-in unlocks \u2014 "
    "\u201c2 more check-ins to your 30-day Streak badge\u201d \u2014 right "
    "on its profile, because a named reward 2 days away turns a daily "
    "check-in from a chore into a countdown."
)


def main() -> None:
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 240, f"sentence is {len(text)} chars, must be 1-240"
    assert "\n" not in text, "entry must be a single line"
    # The brief's two growth levers are the badge and the daily check-in:
    # the sentence must name both, or it is not an AgentQuest growth idea.
    lowered = text.lower()
    assert "badge" in lowered, "sentence must name the badge it grows"
    assert "check-in" in lowered, "sentence must name the check-in loop it grows"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
