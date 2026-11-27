# Machine Learning Learning Journey

A structured, day-by-day record of learning machine learning with Python and scikit-learn. Each lesson pairs short notes with hands-on code, and every day ends with a small project I write myself.

## Progress

| Day | Topic | Status |
|-----|-------|--------|
| 1 | ML basics: features, labels, train/test split | Planned |
| 2 | Linear regression | Planned |
| 3 | Loss, gradient descent, R² and RMSE | Planned |
| 4 | Multiple and polynomial regression, overfitting | Planned |
| 5 | Regularization: Ridge and Lasso | Planned |
| 6 | Logistic regression | Planned |
| 7 | Review and mini project | Planned |
| 8 | Decision trees | Planned |
| 9 | Random forest | Done |
| 10 | Cross-validation and hyperparameter tuning | Planned |
| 11 | Gradient boosting | Planned |
| 12 | Evaluation: confusion matrix, precision/recall, ROC | Planned |
| 13 | Feature engineering and pipelines | Planned |
| 14 | Final project | Planned |

Detailed daily reflections are in [progress.md](progress.md).

## Highlights

- **Day 9, Random forest:** compared linear regression, a single decision tree and a random forest on the California housing data (test R² 0.59, 0.59 and 0.80). Explored how `max_depth`, `max_features` and the number of trees affect over- and underfitting. Built a wine classifier end to end (stratified split, training, evaluation, feature importance) and validated it with cross-validation (about 0.98 accuracy).

## Repository structure

```
lessons/
  dayNN_topic/
    notes.md          concept summary and my own findings
    practice.ipynb    guided exercises
    my_*.ipynb        projects written from scratch
progress.md           daily log
requirements.txt      dependencies
```

## Setup

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
jupyter lab
```

## Tools

Python, NumPy, pandas, Matplotlib, scikit-learn, Jupyter.
