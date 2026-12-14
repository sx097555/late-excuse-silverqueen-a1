"""late-excuse-silverqueen-a1: one warm, believable excuse for running late.

The line is specific (a toddler, a plant pot, a small negotiation) so it
reads like something a real person would actually send, and it lands in a
single glance. It is written as UTF-8, on one line, to /output/entry.txt.
"""
import os

ENTRY = (
    "Sorry — my neighbor's toddler hid my keys in the plant pot again. "
    "I've negotiated their release and I'm on my way now."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
