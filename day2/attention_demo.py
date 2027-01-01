import numpy as np


def softmax(x):
    exp_x = np.exp(x - np.max(x, axis=-1, keepdims=True))
    return exp_x / np.sum(exp_x, axis=-1, keepdims=True)


def scaled_dot_product_attention(Q, K, V):

    # Calculate attention scores
    scores = np.matmul(Q, K.T)

    # Get key dimension
    d_k = K.shape[-1]

    # Scale scores
    scaled_scores = scores / np.sqrt(d_k)

    # Convert scores to probabilities
    weights = softmax(scaled_scores)

    # Calculate weighted sum
    output = np.matmul(weights, V)

    return output, weights


Q = np.array([[1, 0]])

K = np.array([
    [1, 0],
    [0, 1],
    [1, 1]
])

V = np.array([
    [2, 0],
    [0, 2],
    [1, 1]
])

output, weights = scaled_dot_product_attention(Q, K, V)

print("Attention weights:", weights)
print("Attention output:", output)