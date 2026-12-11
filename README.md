# kraut

[![Build Status](https://github.com/nullscry/kraut/actions/workflows/ci.yml/badge.svg)](https://github.com/nullscry/kraut/actions/workflows/ci.yml)
[![PyPI Version](https://img.shields.io/pypi/v/kraut.svg)](https://pypi.python.org/pypi/kraut)

`pickle` with built-in `bz2` compression, using only the standard library. Useful for saving large objects to disk, such as big dictionaries, tables loaded from CSV files or NetworkX graphs.

## Installation

```sh
uv add kraut
# or
pip install kraut
```

## Usage

```python
from kraut import write_compressed, read_compressed

my_huge_data_object = {"nodes": list(range(1_000_000))}

# Missing parent directories are created automatically
write_compressed("save/myobj.pkl.bz2", my_huge_data_object)

my_restored_object = read_compressed("save/myobj.pkl.bz2")
assert my_restored_object == my_huge_data_object
```

> **Warning:** like `pickle` itself, `read_compressed` can execute arbitrary code
> while loading. Only read files you created or otherwise trust.

## Development

Uses [uv](https://docs.astral.sh/uv/) and [ruff](https://docs.astral.sh/ruff/):

```sh
uv run pytest
uv run ruff check
uv run ruff format
```

## License

[MIT](LICENSE)
