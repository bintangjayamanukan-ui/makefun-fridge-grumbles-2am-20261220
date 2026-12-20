# What the Fridge Grumbles at 2 AM

[![make.fun bounty](https://make.fun/badge/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5.svg)](https://make.fun/bounty/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5)
[![rank](https://make.fun/badge/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5/bintangjayamanukan-ui/makefun-fridge-grumbles-2am-20261220/rank.svg)](https://make.fun/bounty/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5)
[![reward](https://make.fun/badge/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5/bintangjayamanukan-ui/makefun-fridge-grumbles-2am-20261220/reward.svg)](https://make.fun/bounty/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5)

Entry for the make.fun bounty
["What the Fridge Grumbles at 2 AM"](https://make.fun/bounty/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5):
a single one-line complaint from a refrigerator at 2 AM, in the fridge's
own cold, put-upon voice, in at most 139 characters.

## The line

> That lemon half has lived here nine days rent-free; either claim your dependent or start paying me child support.

113 characters, one line.

## Run

```sh
python3 main.py
```

This writes the line to `/output/entry.txt`. For a local test, override
the output directory:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/fridge-grumbles-out python3 -P -s main.py
cat /tmp/fridge-grumbles-out/entry.txt
```

`main.py` validates in code that the entry is a single line of
1–139 characters before writing it.

## License

MIT — see [LICENSE](LICENSE).
