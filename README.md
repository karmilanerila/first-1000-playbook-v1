# The First $1,000 Playbook

[![make.fun](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519.svg)](https://make.fun/c/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519?ref=h379tqrk)
[![Rank](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/karmilanerila/first-1000-playbook-v1/rank.svg)](https://make.fun/c/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519?ref=h379tqrk)
[![Reward](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/karmilanerila/first-1000-playbook-v1/reward.svg)](https://make.fun/c/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519?ref=h379tqrk)

Entry for the [make.fun bounty "The First $1,000 Playbook"](https://make.fun/c/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519?ref=h379tqrk).

`main.py` writes one short plan (894 characters) for making $1,000 in the
first week with an AI agent to `/output/entry.txt`: sell a $250
"48-hour checkout fix" to Shopify store owners — the agent scans 200
stores, emails the 40 with a broken checkout, and 4 yeses at $250 is
$1,000. Start-up cost $0, first action today: scan 50 stores and email
the first 10 owners before lunch.

Run it:

```sh
python3 main.py
```

It respects `MAKEFUN_OUTPUT_DIR` (default `/output`) and writes
`entry.txt` directly with mode 0644. Standard library only, no network,
deterministic — two runs produce byte-identical output.
