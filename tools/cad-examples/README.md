# CAD examples

Run from the vulund-dev root with Git and Python 3.11+ on macOS or Linux. The catalog pins every asset by size and SHA-256. The initial download includes source archives. The builders use POSIX file locks. Allow about 500 MiB of local space.

```sh
python3 tools/cad-examples/sync_examples.py
python3 tools/cad-examples/sync_examples.py --offline
```

To reuse an existing Cloud library on the same machine, run this first instead.

```sh
python3 tools/cad-examples/sync_examples.py --offline --archive ../vulund-cloud/.local/cad-examples
```

The default is `.local/cad-examples/` in the primary checkout. Override it with `VULUND_CAD_EXAMPLES_CACHE` or `--cache`. For offline recovery, also copy any retained ZIPs from the old cache into the new cache under `archives/`. The offline command checks the installed assets. Run the online command to repair missing files. The previous index stays available during recovery.

## Find a paired case

Open `INDEX.md` in the cache or search the machine-readable index.

```sh
rg 'vulund/l-bracket' .local/cad-examples/index.jsonl
```

Resolve paths relative to the cache root. Each row describes a unique model. Follow `related` for the matching drawing or part, and `companions` for expectations. Consult `files/vulund/specimens.json` for dimensions and manufacturing assumptions. Keep specified geometry, proposed routes and unknown quantities distinct. MFCAD label numbers encode face associations. Their semantic names are disputed.

Use `--gelso PATH` only for an explicit private inventory. The generated private index contains local paths. Keep that file and the original models out of Git.

## Verify

```sh
python3 -m unittest discover -s tools/cad-examples
python tools/cad-examples/verify_geometry.py --smoke
python tools/cad-examples/verify_geometry.py --mfcad-cache .local/cad-examples
```

The last two commands need the installed library and a Python environment with pythonocc and ezdxf. Smoke mode checks 12 STEP models and 12 drawings. The full check also covers malformed input, which can print a STEP parser error, and samples one model per MFCAD bin when given its cache. Volume comparisons use an absolute tolerance of 0.00001 mm³.

Use `python tools/cad-examples/generate_specimens.py OUTPUT_DIRECTORY` to regenerate the authored specimens into a new directory. Compare geometry before changing any catalog pin because exporters can include timestamps. The public catalog retrieves the original smoke inputs from a pinned Cloud revision. Cloud retains its own small test set for offline runs.
