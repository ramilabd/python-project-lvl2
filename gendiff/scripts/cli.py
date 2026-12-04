import argparse

from gendiff.formatters import FORMATTERS


def run():
    parser = argparse.ArgumentParser(
        description="Compares two configuration files and shows a difference."
    )
    parser.add_argument("first_file")
    parser.add_argument("second_file")
    parser.add_argument(
        "-f",
        "--format",
        choices=FORMATTERS,
        default="stylish",
        help="set format of output (default: %(default)s)",
    )
    return parser.parse_args()
