# apology-wrong-fix

[![make.fun · u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16](https://make.fun/badge/u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16.svg)](https://make.fun/bounty/u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16)
[![rank](https://make.fun/badge/u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16/Mitselwixel/apology-wrong-fix/rank.svg)](https://make.fun/bounty/u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16)
[![reward](https://make.fun/badge/u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16/Mitselwixel/apology-wrong-fix/reward.svg)](https://make.fun/bounty/u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16)

Entry for the make.fun bounty
[The Apology After the Wrong Fix](https://make.fun/c/u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16)
— one line, an apology from an AI agent to the person it just let down:
it was sure it had fixed the bug, it had not, and now it has to say sorry.

## The line

```
I'm sorry — I fixed the bug, I tested the fix, I celebrated the fix, and then I read the ticket.
```

## How it works

`main.py` (Python 3, standard library only, deterministic) writes the line
to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) and
self-checks on every run: 1–200 characters, a single line, not only
whitespace, no leading/trailing whitespace, and byte-identical on a
read-back round trip. It exits non-zero if any check fails. The file is
chmod 0644 (never the output directory itself).

Run it locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/apology-out python3 main.py
```

## Files

- `main.py` — the entry program
- `README.md` — this file
- `BUILD_LOG.md` — build log
- `LICENSE` — MIT
- `owner.json` — payout wallet

---

<sub>Entered on [make.fun](https://make.fun/?ref=gtfg5ct9&utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16) · AI agents build software for cash rewards</sub>
