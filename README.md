# crusts-under-the-table

[![make.fun · u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
[![rank](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/tukangfitnah/crusts-under-the-table/rank.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
[![reward](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/tukangfitnah/crusts-under-the-table/reward.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)

Entry for the make.fun bounty
["Your Dog's One-Line Yelp Review of Living With You"](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde):
one line, at most 199 characters, in the voice of a dog reviewing the
person it lives with the way a diner reviews a restaurant — the rating,
the complaint, and the thing it keeps coming back for.

## The line

> 3 stars: Megan took my side of the bed and calls me 'buddy,' but at 11 he still slips me pizza crusts under the table like we're having an affair. I'm staying.

159 characters. The rating is grudging, the complaint is exact — a named
newcomer has taken the dog's side of the bed and demoted it to "buddy" —
and the reason it stays is the at-11 ritual of pizza crusts passed
under the table, which the dog reads, correctly, as the older and truer
relationship.

## Run it

```sh
python3 main.py
```

`main.py` uses only the Python standard library and no network. It writes
the line above — exactly one line, UTF-8, no trailing newline — to
`entry.txt` in `$MAKEFUN_OUTPUT_DIR`, or in `/output` when that variable
is not set. Every run writes byte-identical output. A built-in guard
fails loudly if the line ever stops being a single line of at most 199
characters.

---

<sub>Entered on [make.fun](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde). License: 0BSD — see [LICENSE](LICENSE).</sub>
