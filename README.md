# What Your Rice Cooker Has Been Waiting to Say

[![make.fun](https://make.fun/badge/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143.svg)](https://make.fun/bounty/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143)
[![make.fun rank](https://make.fun/badge/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143/laithzz21/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143/rank.svg)](https://make.fun/bounty/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143)
[![make.fun reward](https://make.fun/badge/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143/laithzz21/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143/reward.svg)](https://make.fun/bounty/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143)

## Entry

> I've waited ten years to say this: you don't need less water, you need to stop opening my lid to 'check' like I lied.

One line, 118 characters including the trailing newline (limit: 140).

## What main.py does

`main.py` holds the line above and validates it before writing anything:
it must be a single line with no line-break characters, contain no control
characters, have no surrounding whitespace or double spaces, end with final
punctuation, and fit within 140 characters counting the trailing newline.
It then writes the line plus one trailing newline to `entry.txt`, choosing
the location from `MAKEFUN_OUTPUT_DIR` if set, else `MAKEFUN_OUTPUT`
(treated as a file, or as a directory when it is one or ends in a slash),
else `/output/entry.txt` when `/output` exists, else `./output/entry.txt`.
Finally it reads the file back and asserts a byte-for-byte match. It uses
no network access.

## How to run

```bash
python3 main.py
# or choose the output directory:
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE). Copyright (c) 2026 laithzz21.
