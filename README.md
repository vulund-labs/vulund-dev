# Vulund Dev

Start with [Technical English](standards/README.md) to write a behavior, review a requirement or explain a procedure. Each guide has a worked CAD example. The Markdown guides work offline in a fresh checkout.

## Development tools

| Task | Start here |
| --- | --- |
| Find a STEP model and its DXF, check a fixture or build the CAD index | [CAD examples](tools/cad-examples/README.md) |
| Inspect the source and documentation of a pinned upstream release | [Source library](tools/source-library/README.md) |
| Run Cloud's drawing analyzer over a folder | [DXF review](tools/dxf-review/README.md) |
| Reproduce the Python geometry environments | [Environment definitions](environments/README.md) |

Run the following commands from this repository with Python 3.11+ and Git on macOS or Linux. Choose only the library you need.

```sh
python3 tools/cad-examples/sync_examples.py
python3 tools/source-library/sync.py freecad
```

Each command prints the index location. A full source sync without a selector takes about 9 GiB. The CAD library includes 250 STEP models and 120 DXF drawings. Generated indexes, local downloads and private data stay out of Git.

## Test the builders offline

```sh
python3 -m unittest discover -s tools/cad-examples
python3 -m unittest discover -s tools/source-library
```

These tests use disposable local inputs. Cloud owns its service integration tests and the small fixture set needed for them.

## Origins

Vulund Labs moved the development tools and environment definitions from `vulund-cloud` revision `1dc2ab048702bea246c0ee08343240f3a2989e7a` under `tools/`. The vocabulary originated in Vulund Desktop. Each standards guide identifies its source. Upstream projects, standards and datasets retain their own terms. Check the catalog and the original notices before reuse.
