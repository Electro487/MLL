# Machine Learning, Day by Day

Local-only learning folder. Nothing here is uploaded anywhere.

## How it works
- One small lesson per day in `lessons/dayNN_topic/`.
- Each lesson has `notes.md` (the idea in plain words) and `practice.py` (code to run and tweak).
- Ask Claude: "start day N" and it writes the lesson, then you run it and ask questions.
- Log what you learned in `progress.md`.

## Roadmap
| Day | Topic |
|-----|-------|
| 1 | What is ML? Data, features, labels, train/test split |
| 2 | Linear regression (the line of best fit) |
| 3 | Loss, gradient descent, R² and RMSE |
| 4 | Multiple & polynomial regression, overfitting |
| 5 | Regularization: Ridge and Lasso |
| 6 | Logistic regression (classification) |
| 7 | Review + mini project |
| 8 | Decision trees |
| 9 | Random forest |
| 10 | Cross-validation and hyperparameter tuning |
| 11 | Gradient boosting |
| 12 | Evaluation: confusion matrix, precision/recall, ROC |
| 13 | Feature engineering and pipelines |
| 14 | Final project |

## Setup (once)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```
