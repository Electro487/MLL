import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# Fake data: house size (sq m) -> price, with some noise
rng = np.random.default_rng(42)
size = rng.uniform(30, 200, 100).reshape(-1, 1)   # X: features
price = 1000 * size.ravel() + 20000 + rng.normal(0, 15000, 100)  # y: label

# Split: 80% to learn from, 20% to test on
X_train, X_test, y_train, y_test = train_test_split(size, price, test_size=0.2, random_state=0)

model = LinearRegression().fit(X_train, y_train)

print("Train R2:", round(model.score(X_train, y_train), 3))
print("Test  R2:", round(model.score(X_test, y_test), 3))
print("Prediction for 100 sq m:", round(model.predict([[100]])[0]))
