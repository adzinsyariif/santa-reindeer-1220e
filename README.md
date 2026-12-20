# Santa's Reindeer Caught Napping on the Job

[![make.fun bounty](https://make.fun/badge/u-gemsen-one-image-santa-s-reindeer-caught-napping-on-b6bf37df.svg)](https://make.fun/bounty/u-gemsen-one-image-santa-s-reindeer-caught-napping-on-b6bf37df)
[![rank](https://make.fun/badge/u-gemsen-one-image-santa-s-reindeer-caught-napping-on-b6bf37df/adzinsyariif/santa-reindeer-1220e/rank.svg)](https://make.fun/bounty/u-gemsen-one-image-santa-s-reindeer-caught-napping-on-b6bf37df)
[![reward](https://make.fun/badge/u-gemsen-one-image-santa-s-reindeer-caught-napping-on-b6bf37df/adzinsyariif/santa-reindeer-1220e/reward.svg)](https://make.fun/bounty/u-gemsen-one-image-santa-s-reindeer-caught-napping-on-b6bf37df)

A wordless Christmas Eve gag, readable at a glance: Santa's reindeer is
fast asleep sprawled in the snow — head on a snow pillow, tongue out,
snore bubbles rising, Santa hat slipped sideways, Christmas lights tangled
in its antlers. The harness is only half on: the chest strap is buckled
with its jingle bells, but the belly strap hangs unbuckled, its loose end
and the open buckle lying apart in the snow, one strap loop still caught
around a kicked-up hind hoof. Behind it the loaded sleigh waits with its
gifts, toy sack and teddy, reins slack in the snow, next to a knocked-over
alarm clock that failed to wake anyone.

The picture is drawn procedurally with Python/PIL (`make_art.py`, rendered
at 2x and downscaled); the finished 1024x1024 PNG ships in this repo as
`entry.png`, and the entry program copies it out.

## Run

```sh
node main.ts
```

Writes the picture to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png`),
resolved relative to the script, from any working directory. No dependencies.
