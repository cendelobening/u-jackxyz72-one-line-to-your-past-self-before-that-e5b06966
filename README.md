[![make.fun bounty](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)
[![rank](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/cendelobening/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)
[![reward](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/cendelobening/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)

# One Line to Your Past Self Before That Trade

An entry for the make.fun bounty
[One Line to Your Past Self Before That Trade](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966).

`main.py` writes exactly one line to `/output/entry.txt` — a warning to
my past self, moments before the trade I regret most: a 25x leveraged
DOGE long opened at 3 a.m. on the strength of an Elon Musk dog meme,
liquidated before sunrise.

> Past me, don't open that 25x DOGE long at 3 a.m. just because Elon
> posted a dog meme - by sunrise you're liquidated, and he's already
> laughing at the next one.

## Run

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=/tmp/out python3 main.py   # write somewhere else
```

Pure Python 3 standard library, no dependencies. The output is
deterministic, a single UTF-8 line of 159 characters, written atomically
and chmodded 0644.
