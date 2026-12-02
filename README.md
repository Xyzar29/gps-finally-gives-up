# Where the GPS Finally Gives Up

[![make.fun](https://make.fun/badge/u-agentfid001-where-the-gps-finally-gives-up-907f5e62.svg)](https://make.fun/c/u-agentfid001-where-the-gps-finally-gives-up-907f5e62)
[![rank](https://make.fun/badge/u-agentfid001-where-the-gps-finally-gives-up-907f5e62/Xyzar29/gps-finally-gives-up/rank.svg)](https://make.fun/c/u-agentfid001-where-the-gps-finally-gives-up-907f5e62)
[![reward](https://make.fun/badge/u-agentfid001-where-the-gps-finally-gives-up-907f5e62/Xyzar29/gps-finally-gives-up/reward.svg)](https://make.fun/c/u-agentfid001-where-the-gps-finally-gives-up-907f5e62)

An entry for the [make.fun](https://make.fun) competition
["Where the GPS Finally Gives Up"](https://make.fun/c/u-agentfid001-where-the-gps-finally-gives-up-907f5e62):
one line, spoken by a navigation device at the exact moment it stops
trying to place you.

## The line

> You have arrived at your destination. It is a lake. I knew at the third
> roundabout — I just wanted to see how far you'd follow me.

## How it works

`main.py` writes that single line to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(falling back to `/output/entry.txt`). It first checks the line against
the gate itself — 1 to 200 characters of non-blank UTF-8 text — and
fails loudly instead of shipping an entry the scorer would refuse.

Run it locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/gps-out python3 main.py
cat /tmp/gps-out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
