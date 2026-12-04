import sys
from pathlib import Path

import pytest

from gendiff.scripts.gendiff import main

DATA = Path(__file__).parent / "test_data"
FILE1 = str(DATA / "file1.json")
FILE2 = str(DATA / "file2.json")


def test_main(monkeypatch, capsys):
    monkeypatch.setattr(sys, "argv", ["gendiff", FILE1, FILE2])
    main()

    assert "+ verbose: true" in capsys.readouterr().out


@pytest.mark.parametrize(
    "args",
    [
        [FILE1, "no_such_file.json"],
        ["-f", "xml", FILE1, FILE2],
    ],
)
def test_main_error(monkeypatch, args):
    monkeypatch.setattr(sys, "argv", ["gendiff", *args])

    with pytest.raises(SystemExit) as error:
        main()

    assert error.value.code != 0
