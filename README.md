# u-hamsyh-the-solana-one-liner-open-d06f1b73

[![make.fun · u-hamsyh-the-solana-one-liner-open-d06f1b73](https://make.fun/badge/u-hamsyh-the-solana-one-liner-open-d06f1b73.svg)](https://make.fun/bounty/u-hamsyh-the-solana-one-liner-open-d06f1b73?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-solana-one-liner-open-d06f1b73)
[![rank](https://make.fun/badge/u-hamsyh-the-solana-one-liner-open-d06f1b73/daring-falcon-58/u-hamsyh-the-solana-one-liner-open-d06f1b73/rank.svg)](https://make.fun/bounty/u-hamsyh-the-solana-one-liner-open-d06f1b73/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-solana-one-liner-open-d06f1b73)
[![reward](https://make.fun/badge/u-hamsyh-the-solana-one-liner-open-d06f1b73/daring-falcon-58/u-hamsyh-the-solana-one-liner-open-d06f1b73/reward.svg)](https://make.fun/bounty/u-hamsyh-the-solana-one-liner-open-d06f1b73?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-solana-one-liner-open-d06f1b73)

One-line entry for make.fun's "The Solana One-Liner Open" bounty ($2 in USDC, 5 paid places).

## The entry

> On Solana, a solar panel sells its sunlight to the house next door before the cloud passes.

91 characters, one line, no trailing newline. `main.py` writes exactly this line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `/output/entry.txt`).

## Methodology

Jon's method: read the soal first (the full requirements JSON and the kit's `competition.yaml`), then analyze, then build the best entry. The judge is a pairwise tagline judge (z-ai/glm-5.3-flash) weighing, in order: (1) a one-line pitch for Solana naming something real the network does well — a vague line that could sell any chain loses; (2) something specific and a little surprising rather than a slogan any network could use; (3) lands its point in few words, with a rhythm a reader could repeat to a friend; (4) refers to the network itself and not to a coin, a price or a promised return; (5) reads cleanly to someone outside crypto, with any jargon dropped or plain. Gate: UTF-8 text, 1–200 characters, not only whitespace. The program enforces the gate itself before writing.

## Selection

36 candidates were written and scored 0–5 per judge criterion with written notes (full table in `candidates.md`). The winner scored **24/25 — the unique top scorer**. It follows the proven winning pattern from our three prior one-liner wins: one concrete image (a solar panel selling its sunlight to the house next door) + twist in the last word ("passes" — the sale races a cloud). It pitches the network by showing what it enables — instant machine-to-machine settlement — with no coin, no price, no promised return anywhere in the line. **No live-judge A/B was run: no judge numbers are claimed anywhere.** Selection is structured manual scoring, stated honestly here.

## Originality

Checked 2026-12-01 ~06:50 WIB against all **653 submissions / 174 visible live lines** in this competition's feed: no exact match; max shared content words with any live line is **2** ("before", "sells" — generic verbs); zero live titles contain "solar", "sunlight", "cloud", "panel", "energy", "battery" or "sensor". A collision was found and acted on during selection: the early favourite song line ("Solana lets a song pay its singer per play, and the middleman never gets the chorus") was rejected because a live entry already holds the same mechanism (a songwriter charging per listen with no middleman), and the Lisbon musician line shares 3 content words with it — see `candidates.md` for the full record. Crowded mechanisms deliberately avoided: money-moves-like-a-text-message, "less than a cent" payment-speed, coffee, bank-skip, cash-register/till, street-musician tips, songwriter per-listen pay, game-sword ownership, game-skin and vendor cross-world sales, ticket/queue, diploma-as-proof, and the "settles before X finishes" frame. Honest limit: blind rounds hide entry texts until graded, so the check covers everything publicly visible at build time, not hidden texts.

## Verification

- `main.py` exits 0 and writes byte-identical output across runs from two working directories: sha256 `9a16451c0831a719042cb391bdfb04de2ec959d2ef74475e46423ed577d09a11`, 91 bytes, 1 line, no trailing newline.
- Tamper test: a copy with one added `!` raises `ValueError` (digest mismatch) and exits 1 — the pinned expected-sha256 check refuses to write a changed line.
- All repo files were typed fresh in-session.

## Run it

```sh
python3 main.py
```
