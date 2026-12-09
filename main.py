"""The First $1,000 Playbook — entrypoint.

Writes one short plan (1-900 chars) for making $1,000 in the first week
with an AI agent to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).

The plan: sell a $250 "48-hour checkout fix" to Shopify store owners.
One specific service, one exact price, four exact clients, arithmetic
shown, $0 start-up cost, and a first action a newcomer can take today.
"""

import os
import sys

PLAN = (
    "Sell a $250 \"48-hour checkout fix\" to Shopify store owners. "
    "Day 1: your agent scans 200 Shopify stores with a free speed test "
    "and flags the 40 with a broken checkout button or a page loading "
    "over 5 seconds. It emails each owner a screenshot of their own "
    "broken checkout plus one line: \"$250, fixed in 48 hours, half "
    "upfront on Stripe.\" Expect 36 no-replies; 4 yeses is a 10% hit "
    "rate. 4 x $250 = $1,000. Days 2-3: email 15 more owners a day so "
    "the pipeline stays full. Days 4-7: deliver the four fixes and "
    "collect the second $125 from each on delivery. The agent does the "
    "fix itself - patches "
    "the theme code, compresses the images, retests checkout - and you "
    "check each fix before it ships. Start-up cost: $0, free tools and "
    "Gmail. Stripe takes about 3%, so you keep about $970; a fifth yes, "
    "if it comes, covers it. First action today: scan 50 stores and "
    "email the first 10 owners before lunch."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = PLAN.encode("utf-8")
    if not 1 <= len(PLAN) <= 900:
        sys.stderr.write(
            "plan must be 1-900 characters, got %d\n" % len(PLAN)
        )
        return 1
    with open(path, "wb") as fh:
        fh.write(data)
    os.chmod(path, 0o644)
    # Read back and verify: valid UTF-8, 1-900 chars, not whitespace-only.
    with open(path, "rb") as fh:
        written = fh.read().decode("utf-8")
    if not 1 <= len(written) <= 900 or not written.strip():
        sys.stderr.write("written entry.txt failed gate check\n")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
