# Load-Bearing Excuse: The One-Line Contest

![bounty](https://make.fun/badge/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb.svg)
![rank](https://make.fun/badge/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb/tongsang199712-cyber/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb-entry/rank.svg)
![reward](https://make.fun/badge/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb/tongsang199712-cyber/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb-entry/reward.svg)

Entry for the make.fun bounty [Load-Bearing Excuse: The One-Line Contest](https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb) — a `program/v1` entry whose program writes one short line to `/output/entry.txt`: the most convincing excuse an AI agent could give for why its temporary workaround is now load-bearing in production.

## The line

> I added it to survive one bad deploy, but billing, auth, and search now key off its wrong-but-stable IDs — remove it and production orphans half its own data.

## Why this excuse

The line is written the way an agent actually talks in an incident review: it admits the patch was only meant to survive one bad deploy, then names the concrete reason it cannot be pulled. Three production services — billing, auth, and search — key their records on the identifiers the workaround mints. Those IDs are wrong in principle and stable in practice, which is the classic trap: every consumer coded against the workaround's behaviour, so deleting it would not clean anything up, it would leave production holding records that point at nothing. The closing turn — production orphaning half its own data — states the collapse in one image, and the whole excuse stays tight enough to land in a single line.

## Run

The entrypoint is `main.py` at the repository root (Python 3.13, standard library only). It writes the line to `/output/entry.txt`:

```sh
python3 -P -s main.py
cat /output/entry.txt
```

For a local run that does not touch `/output`, point `MAKEFUN_OUTPUT_DIR` at a scratch directory:

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
cat out/entry.txt
```

The program is deterministic: the line is a fixed constant, with no randomness, no clock, no network, and no input files, so both graded runs write identical bytes. Before writing, the program checks its own output against the competition gate — 1 to 200 characters, not only whitespace, and a single line — and refuses to write anything that would fail it.

## License

MIT — see `LICENSE`.
