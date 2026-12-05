#!/usr/bin/env python3
"""Write one original poem about the last message never sent.

The program writes exactly one plain-text poem to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Standard library only; no network, no extra files.
"""

import os
import sys

POEM = """Your name is still the first letter
I type before I remember.

2:14 a.m. The screen is the only light
in the room. I wrote it all out once —
I'm sorry, I miss you, come back,
the whole of it, my thumb hovering
over the blue arrow like a held breath.

Then I read it back and heard
how small it sounded against
everything I never said. Delete.
Delete. Delete. Until only

I hope you're well

was left, and even that
was too much to send.

So it sits there still, Drafts (1),
a small red badge I carry
everywhere — the truest thing
I ever wrote, the one thing
you will never read.
"""


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = POEM.strip() + "\n"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} characters)", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
