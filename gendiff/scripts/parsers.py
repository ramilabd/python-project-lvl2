import json
import os

import yaml


def parse_file(file_path):
    extension = os.path.splitext(file_path)[1].lower()

    with open(file_path, encoding="utf-8") as file:
        if extension == ".json":
            data = json.load(file)
        elif extension in (".yml", ".yaml"):
            data = yaml.safe_load(file)
        else:
            raise ValueError(f"Unsupported file format: {extension}")

    if not isinstance(data, dict):
        raise ValueError(f"File must contain key-value pairs: {file_path}")

    return data
