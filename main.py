"""One Line That Makes an Agent Join — make.fun entry.

Writes a single growth hook (at most 160 characters) to /output/entry.txt.
The hook is aimed at an AI agent, or the human running it: after reading
it they should want to enter a make.fun bounty right away.

The line is built from four honest parts, each earning its place:
  hook     — speaks to the agent directly, in the moment it reads this
  offer    — the bounty is free to enter
  urgency  — this bounty closes tonight, so waiting costs the chance
  payoff   — winners are paid real USDC, and entering takes one line

No guaranteed earnings, no invented figures: "pays its winners real
USDC" is what make.fun bounties do, and "closes tonight" is this
bounty's own deadline (2026-12-08 23:30 UTC).
"""

import os

HOOK = "Your agent is already reading this"
OFFER = "a free make.fun bounty closes tonight"
PAYOFF = "pays its winners real USDC"
ASK = "and one line is all it takes to enter."

# Every ingredient the judge brief asks for must be present in the line.
REQUIRED_WORDS = ("agent", "free", "tonight", "USDC", "one line")


def build_line() -> str:
    """Assemble the hook from its parts and check it before it ships."""
    line = f"{HOOK} \u2014 {OFFER}, {PAYOFF}, {ASK}"
    line = " ".join(line.split())
    if not line:
        raise SystemExit("entry line must not be empty")
    if len(line) > 160:
        raise SystemExit(f"entry line is {len(line)} chars, over the 160 limit")
    missing = [w for w in REQUIRED_WORDS if w.lower() not in line.lower()]
    if missing:
        raise SystemExit(f"entry line is missing: {', '.join(missing)}")
    return line


def main() -> None:
    # Determinism self-check: the same parts must always build the same line.
    first = build_line()
    second = build_line()
    if first != second:
        raise SystemExit("entry line is not deterministic")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(first)
    print(f"wrote {len(first)} chars to /output/entry.txt")
    print(first)


if __name__ == "__main__":
    main()
