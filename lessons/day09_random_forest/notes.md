# Day 9: Random Forest

**One line:** train many decision trees, each a bit different, then combine their answers.

## Why not just one tree?
A single deep tree memorizes the training data (high variance / overfitting). Many different trees make different mistakes, and averaging cancels much of that out.

## How it's built
1. **Bootstrap:** for each tree, sample rows from the training set *with replacement*. Each tree sees a slightly different dataset.
2. **Random features:** at every split, a tree only considers a random subset of features (`max_features`). This makes trees less alike.
3. **Grow** each tree deep (little or no pruning).
4. **Combine:** classification = majority vote; regression = average of predictions.

The combining step is called **bagging** (bootstrap aggregating).

## Key ideas
- **Out-of-bag (OOB) score:** each tree never saw ~37% of the rows. Test each row only on trees that didn't see it, and you get a free validation score (`oob_score=True`).
- **Feature importance:** how much each feature reduced impurity across all trees. Handy, but biased toward features with many unique values.
- Needs no feature scaling. Handles non-linear patterns and mixed feature types.

## Main knobs (hyperparameters)
| Parameter | Meaning | Effect |
|---|---|---|
| `n_estimators` | number of trees | more = steadier, slower; rarely overfits from this alone |
| `max_depth` | tree depth limit | smaller = simpler, less overfit |
| `max_features` | features tried per split | smaller = more diverse trees |
| `min_samples_leaf` | min rows in a leaf | larger = smoother, less overfit |

## Pros / cons
+ Strong default model, robust, little tuning
- Slower and less interpretable than one tree; can't extrapolate beyond the training range in regression

## Check yourself (my answers, corrected)
1. **Why sample rows with replacement?** Each tree gets a slightly different dataset, so the trees differ and make different mistakes. Averaging them cancels many mistakes, so the forest has lower variance than one tree. Side benefit: any single outlier is missing from ~37% of trees, so its influence is diluted.
2. **Why restrict features at each split?** Without it, one strong feature is picked at the top of nearly every tree and the trees look alike. Averaging near-copies helps little. A random subset makes trees less alike (decorrelated), so the ensemble generalizes better on unseen data.
3. **Why is OOB "free"?** Each row is left out of ~37% of trees. Predict that row using only the trees that never saw it, compare to the true label, and average over all rows. It acts like a test set without setting aside a split.

## My experiment results (California housing)
| Model / setting | Train R2 | Test R2 |
|---|---|---|
| Linear regression | 0.609 | 0.594 |
| Single tree | 1.000 | 0.590 |
| Forest (200 trees) | 0.973 | 0.799 |
| max_depth=5 | 0.681 | 0.630 (underfit: too shallow) |
| max_features=2 | 0.975 | 0.818 (more diverse trees, better) |

- OOB score 0.806 was very close to the real test score 0.799.
- A smaller train/test gap is not the goal. The test score is.

## Wine project (written myself)
- 178 samples, 13 features, 3 classes. Stratified 80/20 split.
- 100 trees: train 1.0, test 1.0. CV about 0.98, so the model is truly good; the data is easy.
- Top features: proline, color_intensity, flavanoids.
- 5 trees: test 0.972, importance order changed. More trees = more stable.

## Tuning rules I learned
1. Read the train/test gap first: big gap = overfit, both low = underfit.
2. Never tune on the test set. Use cross-validation (RandomizedSearchCV).
3. A perfect score is a red flag only if there is leakage, duplicates, or a tiny test set.

## Fill in from your video
(Add anything the video explained that you want to remember.)
