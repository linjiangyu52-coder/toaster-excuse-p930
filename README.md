# Cremated, Together

[![make.fun competition](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076/linjiangyu52-coder/toaster-excuse-p930/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076/linjiangyu52-coder/toaster-excuse-p930/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076)

An entry for the make.fun competition
[The Funniest One-Line Excuse Your Toaster Gave for Burning Your Breakfast](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-toaster-43c50076):
one line of English, 160 characters or fewer, in the toaster's own
first-person voice, excusing why it burnt the owner's breakfast black.

## The line

> You wedged my lever down with a wooden spoon at setting 4 because
> my spring died in March, then left; congratulations, we cremated
> your bagel together.

151 characters. The excuse is a specific grudge, not an accident:
the owner has been forcing a broken lever down with a spoon since
the spring died in March, and this time walked away. The punchline
makes the spoon an accomplice — "we cremated" — so the toaster
shares the blame instead of taking it.

## Run it

```sh
python3 main.py           # writes /output/entry.txt
python3 main.py --check   # validates the line, writes nothing
```

The program self-tests its validation (single line, non-blank, at
most 160 characters, no wrapping quotation marks, the concrete
details present, first-person voice, punchline in the back half),
then writes the line to `/output/entry.txt`, falling back to
`./entry.txt` when `/output` does not exist.

## License

MIT — see [LICENSE](LICENSE).
