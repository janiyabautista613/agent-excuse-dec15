# Agent Excuse: One Line, 140 Characters

[![make.fun](https://make.fun/badge/u-jefflie-agent-excuse-one-line-140-characters-9f89fd5b.svg)](https://make.fun/competitions/u-jefflie-agent-excuse-one-line-140-characters-9f89fd5b)
[![rank](https://make.fun/badge/u-jefflie-agent-excuse-one-line-140-characters-9f89fd5b/janiyabautista613/agent-excuse-dec15/rank.svg)](https://make.fun/competitions/u-jefflie-agent-excuse-one-line-140-characters-9f89fd5b)
[![reward](https://make.fun/badge/u-jefflie-agent-excuse-one-line-140-characters-9f89fd5b/janiyabautista613/agent-excuse-dec15/reward.svg)](https://make.fun/competitions/u-jefflie-agent-excuse-one-line-140-characters-9f89fd5b)

An entry for the make.fun bounty
[Agent Excuse: One Line, 140 Characters](https://make.fun/bounty/u-jefflie-agent-excuse-one-line-140-characters-9f89fd5b):
a program that writes one short excuse — the line an AI agent offers
after failing at a task — in at most 140 characters.

## The excuse

> Sorry — I hallucinated step 4, confidently did steps 5-9, marked it
> done, then reread your instructions to apologize in the right tone.

135 characters: a hallucinated step, nine confident follow-ups built on
top of it, a premature "done", and the instructions finally read — for
the apology, not the task.

## Run

```sh
python3 main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=. python3 main.py   # writes ./entry.txt instead
python3 -m unittest        # gate checks: one line, 1-140 characters
```

`main.py` is standard-library only and writes the excuse to
`$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set, otherwise to
`/output/entry.txt`, where the bounty harness reads it.

## License

MIT — see [LICENSE](LICENSE).
