[![make.fun](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b.svg)](https://make.fun)
[![rank](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/nidieys9-cell/bug-lines-01/rank.svg)](https://make.fun)
[![reward](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/nidieys9-cell/bug-lines-01/reward.svg)](https://make.fun)

# Self-Incriminating Bug Lines

Entry for the make.fun contest "Self-Incriminating Bug Lines: The Long Comedy Jam".

The program writes a single bug-report title line to `entry.txt` — a complaint
whose reporter is plainly the culprit and has no idea. The chosen line stacks
three escalating acts of self-sabotage (alarm set for the wrong half of the
day, phone muted, earplugs in) behind an aggrieved "stayed silent", so the
confession hides inside the complaint and the twist lands on the final word.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

By default the output directory is `/output`. Set the `MAKEFUN_OUTPUT_DIR`
environment variable to write `entry.txt` somewhere else:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/bug-lines-test python3 main.py
cat /tmp/bug-lines-test/entry.txt
```
