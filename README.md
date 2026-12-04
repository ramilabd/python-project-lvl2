# Gendiff

[![Actions Status](https://github.com/ramilabd/python-project-lvl2/actions/workflows/hexlet-check.yml/badge.svg)](https://github.com/ramilabd/python-project-lvl2/actions)
[![Python CI](https://github.com/ramilabd/python-project-lvl2/actions/workflows/python-ci.yml/badge.svg)](https://github.com/ramilabd/python-project-lvl2/actions/workflows/python-ci.yml)
[![Quality gate status](https://sonarcloud.io/api/project_badges/measure?project=ramilabd_python-project-lvl2&metric=alert_status)](https://sonarcloud.io/summary/new_code?id=ramilabd_python-project-lvl2)
[![Coverage](https://sonarcloud.io/api/project_badges/measure?project=ramilabd_python-project-lvl2&metric=coverage)](https://sonarcloud.io/summary/new_code?id=ramilabd_python-project-lvl2)

## Описание

**Gendiff** — утилита командной строки и библиотека для сравнения двух конфигурационных файлов (JSON и YAML) и вывода их различий. Учебный проект [Хекслета](https://ru.hexlet.io).

Программа определяет, какие ключи были добавлены, удалены или изменены при переходе от первого файла ко второму, и показывает разницу с помощью знаков `+`/`-` — по аналогии с `diff`, но для структурированных данных, а не текста.

## Требования

- Python 3.11 или новее
- [uv](https://docs.astral.sh/uv/)

## Установка

```bash
git clone https://github.com/ramilabd/python-project-lvl2.git
cd python-project-lvl2
uv sync
```

## Использование

```bash
uv run gendiff first_file.json second_file.json
```

Пример:

```
$ uv run gendiff tests/test_data/file1.json tests/test_data/file2.json
{
  - follow: false
    host: hexlet.io
  - proxy: 123.234.53.22
  - timeout: 50
  + timeout: 20
  + verbose: true
}
```

Форматы вывода задаются опцией `-f`: `stylish` (по умолчанию), `plain`, `json`.

```bash
uv run gendiff -f plain tests/test_data/nested_file1.json tests/test_data/nested_file2.json
```

Использование как библиотеки:

```python
from gendiff import generate_diff

print(generate_diff('file1.json', 'file2.yml', 'plain'))
```

## Разработка

```bash
make lint      # ruff
make test      # pytest
make check     # линтер и тесты
```

## Демонстрация

- [Рекурсивное сравнение файлов JSON и YML](https://asciinema.org/a/1262182)
- [Сравнение файлов JSON и YML (plain формат)](https://asciinema.org/a/1262183)
- [Сравнение файлов JSON и YML (все форматы)](https://asciinema.org/a/1262184)
