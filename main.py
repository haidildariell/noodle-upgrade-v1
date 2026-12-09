"""One Instant Noodle Pack, One Genius Upgrade.

Writes a single genius-upgrade line for instant noodles to entry.txt.
Deterministic, standard library only, no network access.
"""

import argparse
import os
import sys

LINE = (
    "Bloom a heaped spoon of Maesri red curry paste in the pot until it "
    "smells like a Bangkok street stall, turning the broth rosy, fragrant "
    "and softly sweet."
)

DEFAULT_OUTPUT_DIR = "/output"


def resolve_output_dir(args):
    if args.output_dir:
        return args.output_dir
    return os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)


def write_entry(output_dir):
    """Write the upgrade line to entry.txt inside output_dir."""
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    return path


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write the noodle upgrade line to entry.txt."
    )
    parser.add_argument(
        "--output-dir",
        default=None,
        help="Directory to write entry.txt into (default: /output).",
    )
    args = parser.parse_args(argv)
    output_dir = resolve_output_dir(args)
    path = write_entry(output_dir)
    print("Wrote entry to {}".format(path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
