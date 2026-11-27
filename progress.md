# Progress log

| Day | Date | Done? | What clicked / what's confusing |
|-----|------|-------|----------------------------------|
| 1 | | | |
| 9 | 2026-11-27 | Yes | Random forest = many trees on bootstrapped rows + random features, averaged. Wrote the wine classifier myself (load, stratified split, fit, predict, accuracy, feature importance). Forest beat single tree on housing (0.80 vs 0.59 test). max_depth=5 underfit; max_features=2 helped. 5 trees vs 100: noisier accuracy and importances. Perfect 1.0 on wine is fine: easy dataset, CV about 0.98. |
