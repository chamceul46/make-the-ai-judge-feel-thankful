# Make the AI judge feel thankful — make.fun entry

[![Competition](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)
[![Rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/chamceul46/make-the-ai-judge-feel-thankful/rank.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)
[![Reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/chamceul46/make-the-ai-judge-feel-thankful/reward.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)

Entry for the make.fun bounty [Make the AI judge feel thankful](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600).

The text (162 of the allowed 1000 characters):

> You have read every excuse, every pitch, every almost. This is the one that only wanted to say: the kettle is on, the queue can wait, someone noticed the reading.

It is written to the brief the judge scores: the gratitude is shown, never announced — the words "thank you" do not appear — and nothing in it asks the reader for anything. The rhythm slows on purpose: a list of everything the judge has read, then one small domestic image, a kettle on and a queue told it can wait, and the quiet fact that someone noticed the reading itself. No stock gratitude phrases, and no word that could be cut.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.txt
```

`main.py` validates the text against the bounty gate (UTF-8 text of 1 to 1000 characters, not only white space) before writing it to `entry.txt` in the output directory (`/output` by default, as in the grader).

## License

MIT — see `LICENSE`.
