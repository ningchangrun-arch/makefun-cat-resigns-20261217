[![make.fun competition](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28.svg)](https://make.fun/c/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)
[![make.fun rank](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/ningchangrun-arch/makefun-cat-resigns-20261217/rank.svg)](https://make.fun/c/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)
[![make.fun reward](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/ningchangrun-arch/makefun-cat-resigns-20261217/reward.svg)](https://make.fun/c/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)

# The Cat's One-Line Resignation Letter

Every employment relationship has a breaking point, and for one long-suffering house cat it arrived somewhere between the ninth year of unpaid dawn yowling and the monthly litter-box cleaning schedule. This tiny program delivers the notice the way it deserves to be delivered: formally, coolly, and in a single sentence of no more than twenty-five words.

The grievances are specific because vague complaints get ignored — something this cat has clearly learned the hard way. There is the 6 a.m. shift nobody ever compensated, the facilities maintained on a schedule that would shame any workplace, and the final indignity of being summoned for nine years by a noise instead of a name. No pleading, no drama, no second chances. Just an effective date and a signature the human will have to earn back.

Before writing anything, the program validates its own resignation: exactly one line, printable characters only, and a strict word count against the limit. If the note ever broke the rules, it would refuse to file it rather than embarrass itself in front of management.

## Run

```bash
python3 main.py
```

This writes the resignation to `/output/entry.txt` and prints it along with its word count. To write somewhere else, set the `ENTRY_OUTPUT` environment variable:

```bash
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
