import numpy as np

def temperature_softmax(logits, temperature):

    if temperature <= 0:
        raise ValueError("Temperature must be positive")

    scaled_logits = logits / temperature

    exp_values = np.exp(
        scaled_logits - np.max(scaled_logits)
    )

    return exp_values / np.sum(exp_values)


logits = np.array([3.0, 2.0, 1.0])

for temperature in [0.2, 0.5, 1.0, 2.0]:

    probabilities = temperature_softmax(
        logits, temperature
    )

    print("Temperature:", temperature)
    print("Probabilities:", probabilities.round(4))


################## Output ##################
# python -m day2.temperature_demo
# Temperature: 0.2
# Probabilities: [0.9933 0.0067 0.    ]
# Temperature: 0.5
# Probabilities: [0.8668 0.1173 0.0159]
# Temperature: 1.0
# Probabilities: [0.6652 0.2447 0.09  ]
# Temperature: 2.0
# Probabilities: [0.5065 0.3072 0.1863]
######################################################