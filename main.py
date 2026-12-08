#!/usr/bin/env python3
"""Write one system-prompt line that fixes a real coding-agent failure mode.

Failure mode: the agent hallucinates a library API (a function, argument or
behaviour that does not exist) and ships code that looks plausible but fails.
The line forces a verification loop the agent would otherwise skip: check the
call against the real installed library before using it, and say so when it
cannot be verified instead of inventing it.
"""

import os

SENTENCE = (
    "Never write a library call you have not verified: open the installed "
    "package, quote the exact signature you used, and if you cannot check "
    "it, say so and stop."
)


def main() -> None:
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 200, f"sentence is {len(text)} chars, must be 1-200"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
