"""Balanced brackets checker.

Reads the single .in file from the input directory and writes one
"true"/"false" line per input line to the matching .out file.
Only the six ASCII bracket bytes count; every other byte is ignored.
Lines end at LF (byte 10) and nowhere else.
"""

import os

OPEN_TO_CLOSE = {40: 41, 91: 93, 123: 125}  # ( ) [ ] { }
CLOSERS = frozenset((41, 93, 125))
# Every byte except LF and the six brackets. Deleting these in C with
# bytes.translate is safe: brackets and LF are ASCII, and no byte of a
# multi-byte UTF-8 sequence (all >= 128) can equal them, so look-alike
# brackets, BOM, NUL and Unicode separators simply vanish, exactly as
# "all other characters are ignored" requires.
DELETE = bytes(b for b in range(256)
               if b not in (10, 40, 41, 91, 93, 123, 125))


def check(data):
    """Return the output bytes for the whole input file.

    One pass over the bracket/LF bytes only, with an explicit stack of
    expected closers: no recursion, so nests 10,800 deep are fine, and
    state resets at every LF so nothing carries between lines. Empty
    lines (including a trailing one, i.e. a final double LF) each emit
    their own "true". Once a line has failed, its remaining brackets
    are skipped until the LF.
    """
    out = []
    append = out.append
    stack = []  # expected closing byte for each open bracket
    push = stack.append
    pop = stack.pop
    failed = False
    for byte in data.translate(None, DELETE):
        if byte == 10:  # LF ends the line, and only LF does
            append(b"false\n" if failed or stack else b"true\n")
            stack.clear()
            failed = False
        elif failed:
            continue
        elif byte in OPEN_TO_CLOSE:
            push(OPEN_TO_CLOSE[byte])
        elif byte in CLOSERS and (not stack or pop() != byte):
            failed = True
    if data and not data.endswith(b"\n"):
        # The brief promises a trailing LF; answer a final partial
        # line anyway rather than dropping it.
        append(b"false\n" if failed or stack else b"true\n")
    return b"".join(out)


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = next(n for n in os.listdir(input_dir) if n.endswith(".in"))
    with open(os.path.join(input_dir, name), "rb") as f:
        data = f.read()
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, name[:-3] + ".out"), "wb") as f:
        f.write(check(data))


if __name__ == "__main__":
    main()
