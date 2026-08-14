import numpy as np

def _sigmoid(z):
    """Numerically stable sigmoid implementation."""
    return np.where(z >= 0, 1/(1+np.exp(-z)), np.exp(z)/(1+np.exp(z)))

def train_logistic_regression(X, y, lr=0.1, steps=1000):
    """
    Train logistic regression via gradient descent.
    Return (w, b).
    """

    n_samples, n_features = X.shape 

    weights = np.zeros(n_features,dtype=np.float64)
    bias = 0.0
    y = y.reshape(-1)

    for _ in range(steps):
        y_pred = _sigmoid(np.dot(X,weights) + bias)

        dw = (1/n_samples) * np.dot(X.T,(y_pred - y))
        db = (1/n_samples) * np.sum(y_pred - y)

        weights -= lr*dw
        bias -= lr*db 
    
    return weights,bias