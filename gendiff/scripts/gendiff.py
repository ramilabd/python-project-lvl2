import sys

import yaml

from gendiff import generate_diff
from gendiff.scripts.cli import run


def main():
    args = run()
    try:
        result = generate_diff(args.first_file, args.second_file, args.format)
    except (OSError, ValueError, yaml.YAMLError) as error:
        sys.exit(f"gendiff: error: {error}")
    print(result)


if __name__ == "__main__":
    main()
