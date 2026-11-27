# Day 1: What is machine learning?

**Idea:** instead of writing rules, show a program examples and let it find the rules.

- **Features (X):** the inputs (e.g. house size, rooms).
- **Label (y):** what you want to predict (e.g. price).
- **Regression:** predict a number. **Classification:** predict a category.
- **Train/test split:** learn on one part of the data, check on data the model never saw. This tells you if it truly learned or just memorized.

## Today's goal
Run `practice.py`, see a model predict, and compare train vs test score.

## Questions to ask yourself
1. Why can't we just test on the training data?
2. What happens if you change `test_size` to 0.5?
