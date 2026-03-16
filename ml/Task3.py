import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

# Generate synthetic data
np.random.seed(0)

X1 = np.random.rand(100) * 10
X2 = np.random.rand(100) * 20
X3 = np.random.rand(100) * 5

# True coefficients
b0 = 4
b1 = 2
b2 = 3
b3 = -1

# Target variable with noise
Y = b0 + b1*X1 + b2*X2 + b3*X3 + np.random.randn(100)

# Combine features
X = np.column_stack((X1, X2, X3))

# Split data
X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size=0.2)

# Train model
model = LinearRegression()
model.fit(X_train, Y_train)

# Results
print("Intercept (b0):", model.intercept_)
print("Coefficients (b1, b2, b3):", model.coef_)

# Prediction
Y_pred = model.predict(X_test)
print("Predicted values:", Y_pred[:5])