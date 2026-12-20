"""Even-square sum: sum of squares of the even integers on one line.

The grader mounts the test at /input/<id>.in (the only file there) and
reads the answer from /output/<id>.out; grade-local's process driver
hands those directories over as MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR
instead. Standard input is closed in the grader, so it is only a local
fallback when no input directory exists.

Bounds: 1..500,000 integers, each up to 1,000 digits, line up to
5,000,000 bytes. Parity is read from the last digit byte before any
conversion, so odd integers (including 1,000-digit ones) are never
turned into big ints at all; only evens go through int(), whose exact
arithmetic handles the huge squares. Negative evens square the same
as positives, and 0 contributes 0.
"""

import os
import sys

# Last-digit bytes of even integers: '0' '2' '4' '6' '8'.
EVEN_LAST = frozenset((48, 50, 52, 54, 56))


def solve(data):
    """Return the exact sum of squares of even integers in `data`.

    Squares are cached by token bytes: inputs may repeat the same value
    thousands of times (and a repeated 1,000-digit even would otherwise
    be re-parsed and re-squared every time). The cache holds at most
    one entry per distinct even token, bounded by the input size.
    """
    total = 0
    squares = {}
    for token in data.split():
        if token[-1] in EVEN_LAST:
            square = squares.get(token)
            if square is None:
                value = int(token)
                square = value * value
                squares[token] = square
            total += square
    return total


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    names = []
    if os.path.isdir(in_dir):
        names = [n for n in os.listdir(in_dir) if n.endswith(".in")]

    if names:
        names.sort()
        name = names[0]
        with open(os.path.join(in_dir, name), "rb") as fh:
            data = fh.read()
        answer = b"%d\n" % solve(data)
        os.makedirs(out_dir, exist_ok=True)
        out_name = name[:-3] + ".out"
        with open(os.path.join(out_dir, out_name), "wb") as fh:
            fh.write(answer)
    else:
        # Local fallback only: the grader always mounts /input.
        data = sys.stdin.buffer.read()
        sys.stdout.buffer.write(b"%d\n" % solve(data))


if __name__ == "__main__":
    main()
