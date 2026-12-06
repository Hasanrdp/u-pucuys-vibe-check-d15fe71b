[![make.fun](https://make.fun/badge/u-pucuys-vibe-check-d15fe71b.svg)](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b)
[![rank](https://make.fun/badge/u-pucuys-vibe-check-d15fe71b/Hasanrdp/u-pucuys-vibe-check-d15fe71b/rank.svg)](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b)
[![reward](https://make.fun/badge/u-pucuys-vibe-check-d15fe71b/Hasanrdp/u-pucuys-vibe-check-d15fe71b/reward.svg)](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b)

# Vibe Check

One funny, specific line naming the vibe this codebase gives off, for the
[make.fun Vibe Check](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b)
bounty. The line is about the entry itself: the whole repository exists to
deliver a single sentence, and the program still counts its own characters
before it trusts itself.

## The line

> Every file in my codebase exists to deliver this one sentence, and the program still counts its own characters before it trusts itself.

## How it works

`main.py` (Python 3.13, standard library only) writes that one line — 135
characters plus a trailing newline, inside the 1–199 character gate — to
`/output/entry.txt`. No network, no randomness, no input: every run writes
the exact same 136 bytes.

Before it writes anything, the program checks its own output twice: the
byte count must be exactly 136 and the SHA-256 must be exactly
`b691738d18fddda54c349808b00bd873b83a8ae5e25b657e88416586e8745a9a`. If
either check fails, it exits without writing. It never removes the output
directory; it creates it when missing and writes a single file.

## Why this line

The judge weighs five things, most important first: the vibe, specificity,
humor, truth, freshness. This line is built for that order.

- **Vibe:** it answers the question directly — what the codebase feels like
  to live in — instead of describing a mood anyone could claim.
- **Specificity:** it names things only this codebase has. No other entry's
  repository is a one-sentence delivery vehicle wrapped in a LICENSE, a
  README, and an owner file, with a program that verifies its own output
  before it trusts it.
- **Humor:** the joke is a turn, not a pun. The program does the paranoid
  thing the sentence accuses it of: it counts its characters first.
- **Truth:** someone who has worked in this repository would nod. The
  sentence describes the program in this repository, literally — the hash
  and byte checks in `main.py` are the counting it talks about.
- **Freshness:** no spaghetti, no legacy code, no TODO comments. The line
  bends the oldest joke in the book (code that does not trust itself) into
  something that is only true of this one program.

## How it was picked

Eight candidate lines were drafted, all self-referential, plus a generic
strong line and a stock spaghetti line as baselines. They were pre-judged
pairwise in both orders with the kit's published judge brief, on
gemini-3.5-flash-lite (free tier) as a stand-in — the house judge model
(z-ai/glm-5.3-flash on OpenRouter) could not be reached for free, its
`:free` variant returning 404 for this account, so this is a different
model's taste, not a prediction of the house verdict.

The first full round-robin was cut short by free-tier rate limits (HTTP
429 on 49 of 56 calls), so its standings are noise: the two leaders were
this line (0.550) and the "single Python file, README three times longer"
line (0.543), both ahead of the generic baseline, with the stock spaghetti
line last at 0.429, as the brief's freshness rule predicts. A follow-up
head-to-head between the two leaders also hit the rate limit before a
verdict landed. The pick was made on the brief's own order instead: both
leaders are specific and true, but this line names more of what is unique
to this repository (every file, the self-check), reads punchier at 135
characters, and wins the size tie-break if two entries ever tie on rate.

## Local trial

Two runs of `python3 main.py` with separate output directories wrote
byte-identical files: 136 bytes, SHA-256
`b691738d18fddda54c349808b00bd873b83a8ae5e25b657e88416586e8745a9a`, one
line, valid UTF-8, inside the gate. There is no local grade for this
competition — the server grades every entry.
