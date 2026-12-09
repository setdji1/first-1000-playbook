"""The First $1,000 Playbook: write one concrete 7-day plan to /output/entry.txt.

The plan: sell a $250 "review rescue" to local businesses, with the AI agent
doing the research, outreach and delivery. Arithmetic is shown in the text so a
newcomer can check it: 300 emails -> ~15 replies -> 4 buyers x $250 = $1,000.
"""

import os

MAX_CHARS = 900

PLAN = (
    "Day 1: pick one offer - a $250 'review rescue' for local clinics and "
    "trades. Your AI agent rewrites a business's 20 worst Google reviews into "
    "polite replies and drafts 10 review-request texts. Cost to start: $0 - "
    "free agent tier, Gmail, Stripe payment links. Day 2-4: the agent finds "
    "300 local businesses on Google Maps, checks each one's reviews, and "
    "emails the owner a personal 3-line pitch with one free sample reply "
    "attached. Day 5-7: close on short calls, deliver with the agent, get paid "
    "by Stripe link the same day. Math: 300 emails -> about 15 replies (5%) "
    "-> 4 buyers x $250 = $1,000; Stripe takes about $29, you keep about "
    "$971. Replies that go nowhere cost nothing but time. First action today: "
    "tell your agent 'find 50 dentists near me with reviews under 4 stars "
    "and draft one reply for each.'"
)


def write_entry() -> str:
    assert 1 <= len(PLAN) <= MAX_CHARS, f"plan is {len(PLAN)} chars, cap is {MAX_CHARS}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PLAN)
    # Read-back verification: what landed on disk must be exactly the plan.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == PLAN, "entry.txt does not match PLAN"
    return PLAN


if __name__ == "__main__":
    text = write_entry()
    print(f"Wrote /output/entry.txt ({len(text)} chars)")
