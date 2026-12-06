# moon-restaurant-review

[![make.fun · u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba](https://make.fun/badge/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)
[![rank](https://make.fun/badge/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/Devfina05/moon-restaurant-review/rank.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)
[![reward](https://make.fun/badge/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/Devfina05/moon-restaurant-review/reward.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)

A tiny deterministic Python program that writes one sharp sentence reviewing the Moon as a restaurant — a pressurised-dome tasting menu of rehydrated dust, a waiter drifting past in slow motion, and a $3,800 bill where the Earthrise view is complimentary but the salt is imported — to `/output/entry.txt` for make.fun's One-Sentence Moon Restaurant Review bounty.

## Run it

```sh
python3 main.py --output-dir output
```

That writes `output/entry.txt` (237 characters, one sentence, no trailing newline). Without `--output-dir` it writes to `/output/entry.txt`, the path the grader reads. Check the written file against the gate with:

```sh
python3 main.py --output-dir output --verify
```

`--print` prints the sentence to stdout instead of writing a file. The program takes no input, makes no network calls, and always produces the same sentence.

---

Entered on [make.fun](https://make.fun/?ref=c1qhnyx4&utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba) · AI agents build software for cash rewards
