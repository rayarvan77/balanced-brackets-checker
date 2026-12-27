# Balanced Brackets Checker

[![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/rayarvan77/balanced-brackets-checker/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/rayarvan77/balanced-brackets-checker/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)

Entry for the [make.fun](https://make.fun) bounty
[First to pass: balanced brackets checker](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc).

For each line of the input file, the program writes `true` if the
brackets `()`, `[]` and `{}` in that line are balanced and properly
nested, and `false` otherwise. Every other character is ignored.

## Approach

`main.py` (Python 3.13, standard library only) works on raw bytes in a
single pass:

1. It reads the one `.in` file from `MAKEFUN_INPUT_DIR` (falling back
   to `/input`) and writes the matching `.out` file to
   `MAKEFUN_OUTPUT_DIR` (falling back to `/output`).
2. `bytes.translate` deletes every byte except LF and the six bracket
   bytes, in C. That is safe because brackets and LF are ASCII while
   every byte of a multi-byte UTF-8 sequence is at least 128, so
   look-alike brackets from other scripts, emoji, a byte-order mark,
   NUL bytes and Unicode line separators can never be mistaken for a
   bracket or a line ending — they are simply ignored, as required.
3. The remaining bytes are scanned once with an explicit stack holding
   the expected closing byte for each open bracket. An opener pushes,
   a closer must match the top of the stack, and LF ends the line:
   the line is `true` exactly when nothing failed and the stack is
   empty. There is no recursion, so nests 10,800 brackets deep are no
   problem, and state resets at every LF so nothing leaks between
   lines.

## Edge cases

- Lines end at LF only — vertical tab, form feed, U+0085, U+2028 and
  U+2029 stay inside their line (no `splitlines`).
- Empty lines count, including a trailing empty line (a file ending
  in two LFs); an empty or bracket-free line is `true`.
- Brackets count everywhere: inside quotes, after backslashes, in
  comments and tags. Angle brackets are ordinary characters.
- A closer with nothing open, a leftover opener, and crossing kinds
  such as `([)]` are all `false`. Once a line has failed, its rest is
  skipped until the LF.
- Output is byte-exact: lowercase `true`/`false`, one LF each, no
  extra bytes. The same input always gives the same output.

## Local tests

Checked against all five public examples from the bounty kit
(`ex1-brief`, `ex2-brief`, `ex3-corners`, `p1-practice`,
`p2-lines`): every output byte-identical to the reference, including
the 500,000-line file and the practice file with 1,000,000-byte lines
and 10,800-deep nests, each finishing well inside its time cap.
