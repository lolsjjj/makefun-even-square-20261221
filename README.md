[![make.fun · u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/lolsjjj/makefun-even-square-20261221/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/lolsjjj/makefun-even-square-20261221/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

# Even-Square Sum — Exact Big-Integer Solver

First-to-pass entry for the make.fun bounty above: read one line of
space-separated integers and write the sum of the squares of the even
integers. The first entry to pass every hidden test takes the reward,
so correctness across the whole stated input shape is the whole game.

## Interface

Per the kit's rules (which override the brief's stdin/stdout wording),
the grader puts each test's line in `/input/<id>.in` — the only file in
`/input` — and reads the answer from `/output/<id>.out`. `main.py`
discovers that file, derives the stem, and writes the same stem with
`.out`. Nothing is read from standard input and nothing is printed.

## Bounds handled

- 1 to 500,000 integers on one line, at most 5,000,000 bytes.
- Each integer up to 1,000 digits, either sign, plain decimal.
- 5 s per large hidden test, 2 s per small test / public example,
  Python startup included; 1 CPU, 1024 MB, no network.
- Answer is one decimal line (never negative, no leading zero),
  at most ~2,006 digits.

## Method

1. Read the input file as raw bytes and split on whitespace (this also
   tolerates a missing final line feed).
2. Read parity from each token's last byte: ASCII `'0'`–`'9'` codes
   share the digits' parity, so an even integer — including `0` and
   negative evens like `-2` — is exactly a token ending in an even
   byte. Odd tokens are skipped **without converting them**, so shapes
   like 250,000 all-odd integers (1,000 of them 100–1,000 digits) or
   200,000 integers with only 9 evens never pay for big-int parsing of
   values that contribute nothing.
3. Even tokens are converted with Python's exact `int()` and squared
   and summed as arbitrary-precision integers — no floating point and
   no fixed-width arithmetic anywhere, so 1,000-digit evens and values
   around 2^53 / 2^64 / 2^128 stay exact. Squares of long tokens
   (>18 bytes) are cached by token, so the repeats shape (200,000
   integers drawn from 30 distinct values) never re-converts or
   re-squares a huge even thousands of times; small tokens skip the
   cache entirely and pay no dict cost.
4. Write `str(total)` plus a single line feed. With no even integer
   the total is `0`, written as `0`.

The reference approach (split + `int()` on everything) runs the
slowest hidden test in ~0.09 s on the kit's test machine; skipping odd
conversions only makes this faster, leaving a wide margin under the
5 s cap even on a slower grader.

## Verification

- All 4 public examples from the kit (`ex1-brief` → 20, `ex2-brief` →
  0, `ex3-brief` → 104, `p1-practice` → the 240-digit reference)
  reproduce byte-for-byte.
- Self-made boundaries: all-odd line (answer 0), negative evens only,
  a single 1,000-digit negative even, a lone `0`, `-7 0 5`, and a
  500,000-integer line checked against an independent computation.
- Read-only grader simulation: repo copied read-only, run as
  `python3 -P -s main.py` with CWD `/`, twice, byte-identical output.

## Files

- `main.py` — the solver (Python 3.13, standard library only).
- `LICENSE` — MIT.
- `.makefun/owner.json` — the submitting account's bound wallet.

Authored by lolsjjj, 2026-12-21.
