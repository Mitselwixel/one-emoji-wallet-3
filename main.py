#!/usr/bin/env python3
"""One Emoji for Your Wallet Today — entry: bomb (U+1F4A3).

Reads entry.txt from the same directory as this script and writes its
contents verbatim to <OUTPUT_DIR>/entry.txt. Standard library only.
No network access, no other files read, no chmod on /output itself.
"""

import os
import sys


def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    entry_path = os.path.join(script_dir, "entry.txt")

    with open(entry_path, "rb") as f:
        data = f.read()

    # Validate: the entry must be exactly one Unicode code point and not
    # whitespace-only. Reject before touching the output directory so a
    # bad entry never produces an output file.
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        sys.stderr.write("error: entry.txt is not valid UTF-8\n")
        sys.exit(1)
    if len(text) != 1:
        sys.stderr.write(
            "error: entry.txt must contain exactly one emoji code point, "
            "got %d code points\n" % len(text)
        )
        sys.exit(1)
    if text.isspace():
        sys.stderr.write("error: entry.txt must not be whitespace only\n")
        sys.exit(1)

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    out_path = os.path.join(output_dir, "entry.txt")
    with open(out_path, "wb") as f:
        f.write(data)

    sys.stdout.write("wrote %d bytes to %s\n" % (len(data), out_path))


if __name__ == "__main__":
    main()
