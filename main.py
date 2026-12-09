"""One sentence to grow AgentQuest: a streak + referral badge loop.

The entry sentence proposes a daily check-in streak that unlocks rare,
shareable streak badges, plus a referral badge minted when a holder
brings a friend back the next day — tying both badge mints and daily
check-ins to the same loop.
"""

ENTRY = "Give every daily check-in a growing streak multiplier that unlocks a rare, shareable streak badge at 7, 30 and 100 days, and let holders mint a matching referral badge for each friend they bring back the next day."

assert ENTRY.strip(), "entry must not be blank"
# One sentence only: a single terminal period, no abbreviations or breaks.
assert ENTRY.count(".") == 1, "entry must be exactly one sentence"
assert ENTRY.strip().endswith("."), "entry must end with a terminal period"
assert 1 <= len(ENTRY) <= 240, "entry must be 1-240 characters"

try:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
except OSError:
    with open("entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

print(ENTRY)
