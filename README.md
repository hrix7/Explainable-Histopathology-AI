# Explainable Histopathology AI

A reproducible starter research pipeline, independently developed for the biomedical engineering portfolio. **Current stage: tested synthetic baseline and data-integrity foundation.** The project title describes the intended research direction, not an implemented clinical detector.

## Run locally

Python 3.11; no downloads, credentials, GPU or third-party packages required.

```sh
python3 -m unittest discover -s tests -v
python3 pipeline.py --verify
# After an intentional tested source change:
python3 pipeline.py
python3 pipeline.py --verify
```

`src/method.py` defines the modality-specific generator, features and evaluation. `src/common.py` audits group-disjoint train/validation/test records, rejects exact duplicate payloads and evaluates fixed baselines. Reports include source/config/data hashes; `--verify` recomputes all bytes and fails on tampering or stale artifacts. `results/preview.json` contains one synthetic test example; the complete fixture set is regenerated in memory and its hash is recorded. Results in `results/` are measured on original synthetic fixtures only. No metrics are manually filled in. See [current report](results/report.md) and [data provenance](docs/DATA_PROVENANCE.md).

Daily GitHub Actions use read-only permissions and pinned actions to test and verify the committed report before rebuilding. They never push code, download patient data or spend on compute. The separately configured daily coding schedule selects substantive source improvements, runs full tests before normal pushes, follows hosted CI and updates the existing portfolio with the exact verified snapshot.

## Next steps

See DEVELOPMENT_BACKLOG.md. Real-data adapters, CNN/Transformer training, uncertainty and clinically meaningful evaluation require a verified release and suitable resources. No clinical use or diagnostic validity.

## December 15 — Inference integrity
Adapted the reviewed synthetic EEG prediction contract: validate model normalization/center shapes and numeric feature domains, reject nonrepresentable standardized features/distances, and compute Euclidean distance without overflowing squared intermediate values. Independent analytic center/tie, 1e200 magnitude, malformed-model and overflow fixtures added. Valid synthetic data and complete evaluation remain unchanged. No real disease inference or clinical validity. Next: release-specific dataset adapters after terms/checksum/grouping verification; review training numeric limits before broader model inputs.
