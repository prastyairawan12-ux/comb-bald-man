"""Sell a Comb to a Bald Man in One Line — entry program.

Writes the chosen sales line to /output/entry.txt with an explicit
UTF-8 encoding, enforces the competition gate (1-199 characters),
and verifies the write by reading the file back and comparing it
byte-for-byte with the intended text, including a sha256 self-check
against the known-good hash of the approved entry.
"""

import hashlib
import os
import sys

ENTRY = "This comb is only $2, and it works on beards, eyebrows, and the one hair you are saving for a special occasion."

# sha256 of ENTRY encoded as UTF-8 with no trailing newline.
EXPECTED_SHA256 = "e08091275530d63d0637694a4a9aa7f0be9e173e7321a5abc6747d51a95c7129"

MIN_CHARS = 1
MAX_CHARS = 199

OUTPUT_PATH = "/output/entry.txt"


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    sys.exit(1)


def main() -> None:
    # Gate: length, single line, and no trailing whitespace/newline.
    if not (MIN_CHARS <= len(ENTRY) <= MAX_CHARS):
        fail(
            f"entry is {len(ENTRY)} characters, "
            f"outside the gate of {MIN_CHARS}-{MAX_CHARS} characters."
        )
    if "\n" in ENTRY or "\r" in ENTRY:
        fail("entry must be a single line with no newline characters.")
    if ENTRY != ENTRY.strip():
        fail("entry must not have leading or trailing whitespace.")

    expected_bytes = ENTRY.encode("utf-8")
    if hashlib.sha256(expected_bytes).hexdigest() != EXPECTED_SHA256:
        fail(
            "entry text does not match the approved hash — "
            "the entry constant was changed; refusing to write."
        )

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)

    # Write with newline translation disabled so no trailing newline
    # or platform line-ending conversion can ever creep in.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()

    if written != expected_bytes:
        fail(
            "/output/entry.txt does not match the intended entry "
            "byte-for-byte."
        )
    if written.endswith(b"\n"):
        fail("/output/entry.txt must not end with a trailing newline.")

    actual_hash = hashlib.sha256(written).hexdigest()
    if actual_hash != EXPECTED_SHA256:
        fail(
            f"sha256 self-check failed: got {actual_hash}, "
            f"expected {EXPECTED_SHA256}."
        )

    print(
        f"Wrote {len(written)} bytes to {OUTPUT_PATH} "
        f"(verified, sha256 {actual_hash})."
    )


if __name__ == "__main__":
    main()
