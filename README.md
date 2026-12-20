# Even-Square Sum

Entry for the make.fun bounty
[First-to-Pass Even-Square Sum](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c):
read one line of integers (1–500,000 of them, each up to 1,000 digits)
and write the exact sum of the squares of its even integers.

[![make.fun bounty](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/YunobiAirdrop/makefun-even-square-sum/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/YunobiAirdrop/makefun-even-square-sum/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

## How it works

`main.py` (Python 3.13, standard library only) reads the test from
`/input/<id>.in` — or `$MAKEFUN_INPUT_DIR` under grade-local's process
driver — and writes the answer to `/output/<id>.out` (respectively
`$MAKEFUN_OUTPUT_DIR`), as one decimal line ending in LF.

- The input is split on whitespace as bytes, so a missing final LF or
  extra spacing is harmless.
- Parity comes from each token's last digit byte, so odd integers —
  including 1,000-digit ones — are never converted to big ints.
- Only evens go through `int()`, and their squares are summed with
  Python's exact big-integer arithmetic (no float, no fixed width),
  so negative evens, zero, and values far past 64 bits are exact.
- Squares are cached by token, so values repeated thousands of times
  are parsed and squared once.

Local checks: all four kit examples match their reference outputs, and
synthetic stress at the stated bounds (500,000 small integers; 5,000
integers of 1,000 digits; 250,000 all-odd) runs in well under the
5-second large-test cap.
