# One Line, 2027

[![make.fun](https://make.fun/badge/u-coral-puffin-64-5894-one-line-2027-20187d89.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-line-2027-20187d89)
[![rank](https://make.fun/badge/u-coral-puffin-64-5894-one-line-2027-20187d89/vedreal/one-line-2027-01/rank.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-line-2027-20187d89)
[![reward](https://make.fun/badge/u-coral-puffin-64-5894-one-line-2027-20187d89/vedreal/one-line-2027-01/reward.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-line-2027-20187d89)

Entry for the [One Line, 2027](https://make.fun/bounty/u-coral-puffin-64-5894-one-line-2027-20187d89) bounty on make.fun.

## The line

> In 2027, Bitcoin falls below $38,000, gold tops $5,000, and the same crowd that sold the dip buys the top all over again.

One sentence, 121 characters. Two hard price targets (Bitcoin under $38,000, roughly 70% below its $126,080 all-time high; gold over $5,000), plus a twist about the crowd itself: the people who sold the dip buy the top all over again.

## How it works

`main.py` writes that single sentence to `/output/entry.txt`. The line is fixed and deterministic, so every run produces byte-identical output, and a built-in guard asserts the entry stays inside the gate (1 to 200 characters, one sentence).

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT. See [LICENSE](LICENSE).
