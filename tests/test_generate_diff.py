import json
from pathlib import Path

import pytest

from gendiff import generate_diff

DATA = Path(__file__).parent / "test_data"


def get_path(name):
    return str(DATA / name)


@pytest.mark.parametrize("extension", ["json", "yml"])
@pytest.mark.parametrize(
    "prefix, format_name, expected_name",
    [
        ("", "stylish", "expected_flat_stylish.txt"),
        ("nested_", "stylish", "expected_nested_stylish.txt"),
        ("nested_", "plain", "expected_nested_plain.txt"),
        ("nested_", "json", "expected_nested_json.txt"),
    ],
)
def test_generate_diff(extension, prefix, format_name, expected_name):
    actual = generate_diff(
        get_path(f"{prefix}file1.{extension}"),
        get_path(f"{prefix}file2.{extension}"),
        format_name,
    )
    expected = (DATA / expected_name).read_text(encoding="utf-8")

    assert actual == expected.rstrip("\n")


def make_files(tmp_path, data1, data2):
    first = tmp_path / "first.json"
    second = tmp_path / "second.json"
    first.write_text(json.dumps(data1), encoding="utf-8")
    second.write_text(json.dumps(data2), encoding="utf-8")
    return str(first), str(second)


def test_bool_and_number_are_different(tmp_path):
    files = make_files(tmp_path, {"key": 1}, {"key": True})

    assert generate_diff(*files, "plain") == (
        "Property 'key' was updated. From 1 to true"
    )


def test_list_values(tmp_path):
    files = make_files(tmp_path, {"key": [True, None]}, {"key": 1})

    assert "- key: [true, null]" in generate_diff(*files)
    assert "From [complex value] to 1" in generate_diff(*files, "plain")


@pytest.mark.parametrize(
    "name, content",
    [
        ("empty.yml", ""),
        ("list.json", "[1]"),
        ("data.txt", "text"),
    ],
)
def test_wrong_file(tmp_path, name, content):
    path = tmp_path / name
    path.write_text(content, encoding="utf-8")

    with pytest.raises(ValueError):
        generate_diff(str(path), str(path))
