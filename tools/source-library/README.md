# Vulund source library

Build the library from the vulund-dev checkout with Python 3.11 or later and Git.

```sh
python3 tools/source-library/sync.py
```

The script prints the path to the local index. The default is `.local/source-library/INDEX.md` in the primary vulund-dev checkout. Start at **STEP surface area** or **Gelso STEP processing** for the historical lookup. The context links to the original call and dependency evidence, the bundled Draft tree, historical FreeCAD 0.21.2, and FreeCAD 1.1.4 for comparison. Project pages identify the revision and distinguish bundled, separately collected, and online documentation. Use the pinned upstream link and the exact line or heading for a source citation.

## Sync and verify

```sh
python3 tools/source-library/sync.py freecad
python3 tools/source-library/sync.py gelso-step --offline
```

The optional argument selects a project, snapshot, Gelso context, or engineering topic. Offline mode reads cached Git objects and regenerates links. Sync reports required downloads or checks that failed and exits unsuccessfully if any selected item failed. Previously verified items remain available through the index. See `receipts.json` in the cache for details.

Use `VULUND_REFS_CACHE` to move or override the shared cache and `VULUND_GELSO` to choose the private, read-only Gelso input. Private lookup requires an explicit path. The public library can be fetched from the tracked catalog on a clean machine. Supply `--archive PATH` or `VULUND_REFS_ARCHIVE` to seed it from an archived dev-harness copy.

## Read and compare code

Use paths from the generated index and ordinary file tools. For example, from the primary vulund-dev checkout:

```sh
repo=.local/source-library/git/freecad.git
git --git-dir="$repo" diff refs/catalog/freecad-gelso refs/catalog/freecad -- src/Mod/Part/App/TopoShapePyImp.cpp
rg -n 'getArea\(' .local/source-library/trees/freecad-gelso/src/Mod/Part/App/TopoShapePyImp.cpp
```

Use the cache's detached trees for reading. For an additional revision, fetch into a research ref and create a separate detached worktree. Run these commands between syncs.

```sh
git --git-dir="$repo" fetch --depth=1 --no-tags origin refs/tags/0.21.1:refs/research/freecad-0.21.1
git --git-dir="$repo" worktree add --detach .local/source-library/research/freecad-0.21.1 refs/research/freecad-0.21.1
```

Fetch more history on demand with `git fetch --deepen=N` and the appropriate source ref. Edit `catalog.toml` to enroll a reviewed immutable commit. All reference material is for inspection. Check the cited license evidence before reusing code or docs.

Run the acquisition tests with `python3 -m unittest discover -s tools/source-library -p 'test_*.py'`.
