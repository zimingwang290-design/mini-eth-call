# ETH tomorrow price call: bearish to $1,370.
# Basis: ETH at $1,425.47 (Dec 9, 02:24 UTC), 24h range $1,406.2-$1,466.8.
# Catalyst: the Dec 10 US CPI print; a hot print fades risk appetite.
# Invalidation: a daily close above $1,468 kills the call.
"""This program writes a one-line ETH price call for tomorrow to entry.txt for a make.fun contest entry."""

import os

MAX_CHARS = 240
ENTRY_TEXT = "Bearish: ETH slides to $1,370 tomorrow as the Dec 10 US CPI print lands hot and risk appetite fades; call is dead if ETH closes above $1,468."

def main():
    assert 1 <= len(ENTRY_TEXT) <= MAX_CHARS
    assert ENTRY_TEXT.strip() != ""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    file_path = os.path.join(output_dir, "entry.txt")
    with open(file_path, "wb") as f:
        f.write(ENTRY_TEXT.encode("utf-8"))
    os.chmod(file_path, 0o644)
    print(len(ENTRY_TEXT))

if __name__ == "__main__":
    main()
