# Review a DXF collection

Run from vulund-dev beside a vulund-cloud checkout. This tool calls Cloud's `services.dxf_analysis`. Use its DXF environment or create a local one with Python 3.12.

```sh
python3.12 -m venv .local/dxf-env
.local/dxf-env/bin/python -m pip install -r environments/dxf/requirements.txt
PYTHONPATH=../vulund-cloud .local/dxf-env/bin/python tools/dxf-review/review_drawings.py .local/cad-examples/files > .local/review.jsonl
```

Each line records the file, hash, analysis status, part count and diagnostic counts. Compare the same hashes across runs. Review diagnostics before using the measurements. Use `--layer-zero-cut` only for a drawing convention that assigns layer 0 to cuts.
