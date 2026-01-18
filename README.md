# fetchmd
Python library and CLI to fetch any web page as Markdown

## Testing

Run tests on a single Python version:

```sh
uv run --python 3.12 --with pytest -- pytest
```

Run the supported-version matrix:

```sh
./scripts/test-matrix.sh
```

Override versions (space-separated):

```sh
PY_VERSIONS="3.10 3.11 3.12 3.13 3.14" ./scripts/test-matrix.sh
```
