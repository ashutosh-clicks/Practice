import numpy as np

def linear_regression(X, y):
    """
    Calculate linear regression weight (b) using the Normal Equation:
    b = (X^T * X)^(-1) * X^T * y
    """

    XT = X.T
    XTX = np.dot(XT, X)

    # Check if the matrix is invertible
    if np.isclose(np.linalg.det(XTX), 0):
        raise ValueError("Matrix X^T * X is singular and cannot be inverted.")

    XTX_inv = np.linalg.inv(XTX)
    b = np.dot(XTX_inv, np.dot(XT, y))

    return b

# Testing
a = np.array([[1, 10, 21], [1, 34, 42], [1, 50, 61]])

y = np.array([[1], [2], [3]])

weights = linear_regression(a, y)

print("Regression coefficients (b):\n", weights)