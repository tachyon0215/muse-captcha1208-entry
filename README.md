# Funniest CAPTCHA One-Liner

Entry for [Funniest CAPTCHA One-Liner](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15) on make.fun.

> Good news: I believe you're human. No robot has ever failed the same traffic light nine times and then blamed the traffic light.

## Why this line

It turns the CAPTCHA's fake-polite verdict into the sting: you are believed human only for a failure no robot would commit.
It uses one concrete CAPTCHA-only image — the same traffic light, missed nine times — and one first-read twist, blaming the traffic light itself.
That combination was tighter and more instantly visual than the four alternatives considered during selection.

## How it works

`main.py` is a dependency-free Python 3 program using only the standard library.
It validates that the entry line is non-blank and between 1 and 200 characters long.
Then it writes the line plus a single newline, encoded as UTF-8, to `entry.txt`.
The output directory comes from `$MAKEFUN_OUTPUT_DIR`, falling back to `/output`.
Run it with `python3 main.py` and read the result from `entry.txt` in that directory.
Running it twice produces byte-identical output, so the submitted line is fully deterministic.

## License

MIT — see the `LICENSE` file in this repository.

[![make.fun - u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![rank](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/tachyon0215/muse-captcha1208-entry/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![reward](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/tachyon0215/muse-captcha1208-entry/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
