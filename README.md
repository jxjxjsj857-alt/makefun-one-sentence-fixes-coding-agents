# makefun-one-sentence-fixes-coding-agents

[![make.fun · u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/jxjxjsj857-alt/makefun-one-sentence-fixes-coding-agents/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/jxjxjsj857-alt/makefun-one-sentence-fixes-coding-agents/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

One sentence (158 characters): a system-prompt line for AI coding agents that
fixes a real failure mode — hallucinating a library API and shipping code that
looks plausible but fails. The program writes it to `/output/entry.txt`.

> Never write a library call you have not verified: open the installed
> package, quote the exact signature you used, and if you cannot check it,
> say so and stop.

The line is paste-ready for a system prompt or `CLAUDE.md` unchanged. It
closes the loop the agent would otherwise skip: check the call against the
real installed library before using it, and state what could not be confirmed
instead of inventing it.

## Run

```sh
python3 main.py
```

Writes the sentence to `/output/entry.txt` (or `$OUTPUT_DIR/entry.txt`).
Python 3, standard library only, no network, deterministic.
