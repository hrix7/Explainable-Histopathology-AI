# Development log

## December 8, 2026
Implemented the original CPU-only synthetic starter and evidence gates. Tests and deterministic artifact verification must pass before initial commit/push. No public biomedical data acquired, no clinical validity or real-data performance claimed.

## December 10 — Strict centroid training domain
Reject boolean/float/string aliases and out-of-range training labels before feature extraction; reject invalid class counts and nonnumeric/nonfinite/boolean features. Adapted the reviewed EEG starter contract with independent hand-centroid and holdout-independence tests. Existing valid synthetic cohorts and evaluation values unchanged. Next: dataset-specific integrity adapters and realistic nuisance conditions, after exact provenance/grouping review. No real-data or clinical-performance claim.

## December 15 — Inference integrity
Adapted the reviewed synthetic EEG prediction contract: validate model normalization/center shapes and numeric feature domains, reject nonrepresentable standardized features/distances, and compute Euclidean distance without overflowing squared intermediate values. Independent analytic center/tie, 1e200 magnitude, malformed-model and overflow fixtures added. Valid synthetic data and complete evaluation remain unchanged. No real disease inference or clinical validity. Next: release-specific dataset adapters after terms/checksum/grouping verification; review training numeric limits before broader model inputs.
