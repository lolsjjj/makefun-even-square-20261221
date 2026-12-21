#!/usr/bin/env python3
"""Even-Square Sum -- first-to-pass solver (make.fun).

Reads the single case file /input/<id>.in (one line of space-separated
decimal integers, 1 to 500,000 of them, each up to 1,000 digits, either
sign) and writes the sum of the squares of the even integers, as one
decimal line, to /output/<id>.out. Standard input is closed and
standard output is not read by the grader, so neither is used.

Method: split the raw bytes on whitespace. Parity is read from each
token's last byte -- the ASCII codes of '0'..'9' have the same parity
as the digits themselves, so an even integer (0 and negative evens
included) is exactly a token whose last byte is even. Odd tokens are
skipped without ever converting them, which keeps the all-odd and
few-even hidden shapes (hundreds of thousands of tokens, some with
1,000 digits) cheap. Even tokens go through Python's exact int() and
are squared and summed as big integers, so values far beyond 64 bits
or float precision stay exact; the answer (at most ~2,006 digits) is
written with a single trailing line feed.

Python 3.13, standard library only, no network.
"""

# Authored by lolsjjj for the make.fun even-square bounty, 2026-12-21.

import os


def solve(data):
    """data: raw bytes of the input line. Returns the answer as bytes."""
    total = 0
    # Squares of long even tokens, keyed by the token bytes. The kit's
    # repeats shape draws 200,000 integers from only 30 distinct values;
    # if any of those is a huge even, converting and squaring it
    # thousands of times is the only way this task gets slow. Caching
    # tokens longer than 18 bytes (past 64-bit range, where conversion
    # starts to cost) makes repeats O(1) after the first sighting,
    # while the common small-integer path pays no dict cost at all.
    cache = {}
    for tok in data.split():
        # Last byte parity == last digit parity == integer parity.
        # This holds for negative integers too: -2 ends in '2' (even),
        # -3 ends in '3' (odd), and 0 ends in '0' (even, adds 0).
        if not tok[-1] & 1:
            if len(tok) > 18:
                sq = cache.get(tok)
                if sq is None:
                    x = int(tok)
                    sq = x * x
                    cache[tok] = sq
                total += sq
            else:
                x = int(tok)
                total += x * x
    return str(total).encode() + b"\n"


def main():
    in_dir = "/input"
    out_dir = "/output"
    names = sorted(os.listdir(in_dir))
    in_name = None
    for name in names:
        if name.endswith(".in"):
            in_name = name
            break
    if in_name is None:
        in_name = names[0]
    stem = in_name[:-3] if in_name.endswith(".in") else in_name
    with open(os.path.join(in_dir, in_name), "rb") as f:
        data = f.read()
    out = solve(data)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, stem + ".out"), "wb") as f:
        f.write(out)


if __name__ == "__main__":
    main()
