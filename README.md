# Write the Letter a Friend Needs After Their First Crypto Mistake

<!-- SPDX-License-Identifier: MIT -->

[![make.fun · u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)
[![rank](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/Saripudin7/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/rank.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)
[![reward](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/Saripudin7/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/reward.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)

A short, warm letter to a friend who has just made their first crypto
mistake: it names how the mistake feels, passes on one honest lesson
worth keeping — never put in money you need to live on — and leaves the
friend steadier and willing to keep going.

## The entry

> Dear friend,
>
> I know that sick feeling — refreshing the price, wishing you could
> undo one tap. I've been there. The money hurts, but the worst part
> is the voice saying you're stupid for trying. You're not.
>
> Here's the one thing I learned the hard way: never put in money you
> need to live on. If losing it keeps you up at night, it was too
> much — not because you're weak, but because that money already had
> a job.
>
> You didn't lose your judgment. You paid for a lesson most people
> pay a lot more for. Next time, start small. Keep the money you live
> on far away from the money you risk.
>
> You're still you. This doesn't get to be the end of your story.
>
> — A friend who's been there

## How it works

`main.py` (Python 3, standard library only) writes the letter to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). Before
writing, it validates the entry against the gate: 1–700 characters, not
only whitespace, valid UTF-8. The output is fully deterministic — the
same letter, byte for byte, on every run.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
