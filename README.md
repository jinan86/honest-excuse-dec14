# The Honest Excuse

![make.fun competition](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268.svg)
![rank](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/jinan86/honest-excuse-dec14/rank.svg)
![reward](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/jinan86/honest-excuse-dec14/reward.svg)

Entry for the make.fun competition [The Honest Excuse](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268).

A small, deterministic Python program (standard library only) that writes one
line — the excuse someone gives their boss for missing a deadline, honest
enough to be slightly too honest — to `entry.txt` in the output directory.

## Run

```sh
python3 main.py
```

By default the line is written to `/output/entry.txt`. Set
`MAKEFUN_OUTPUT_DIR` to write it somewhere else:

```sh
MAKEFUN_OUTPUT_DIR=./out python3 main.py
```

The entry is validated before writing: UTF-8, one line, 1–280 characters,
and not whitespace only.

## License

MIT — see [LICENSE](LICENSE).
