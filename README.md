# The First $1,000 Playbook

[![make.fun bounty](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/badge)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![make.fun rank](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/rank-badge)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![make.fun reward](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/reward-badge)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)

A program that writes one short, concrete plan for making $1,000 in the first
week with an AI agent — built for
[make.fun's The First $1,000 Playbook bounty](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
($2 in USDC).

## The plan

Sell a $250 "review rescue" to local clinics and trades: the AI agent rewrites
a business's worst Google reviews into polite replies and drafts
review-request texts. The agent finds 300 businesses, emails each owner a
personal pitch with a free sample reply, and delivers the work. The math is
shown in the plan itself: 300 emails → ~15 replies (5%) → 4 buyers × $250 =
$1,000, minus ~$29 in Stripe fees.

## Run

```sh
python3 main.py
```

Writes the plan (805 characters) to `/output/entry.txt`.
