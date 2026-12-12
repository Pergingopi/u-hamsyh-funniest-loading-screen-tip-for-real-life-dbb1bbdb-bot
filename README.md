# Funniest Loading Screen Tip for Real Life

[![make.fun](https://make.fun/badge.svg)](https://make.fun/c/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb)

A tiny standard-library Python program that writes one loading-screen
tip about surviving everyday adult life to `/output/entry.txt`.

The tip is a single sentence of at most 25 words, in second person,
with the fake-helpful voice of a loading screen. The program validates
the word and character limits before writing, clears only the contents
of the output folder, and leaves `entry.txt` with mode 0644.

Run it with:

```sh
python3 -P -s main.py
```

Set `MAKEFUN_OUTPUT_DIR` to write somewhere other than `/output`
for a local check. No network, no randomness, no dependencies.
