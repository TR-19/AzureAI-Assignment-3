import numpy as np

# Input sequence
sequence = [1, 2, 3, 4]

# Initial hidden state
hidden = 0

print("RNN Simulation Output:\n")

# Simulating RNN behavior
for i, x in enumerate(sequence):
    hidden = 0.5 * hidden + x
    print(f"Step {i+1} | Input: {x} | Hidden State: {hidden}")