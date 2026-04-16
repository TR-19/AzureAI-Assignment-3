import torch
import torch.nn as nn

# CNN Model
class CNN(nn.Module):
    def __init__(self):
        super(CNN, self).__init__()
        
        self.conv = nn.Conv2d(1, 16, 3)
        self.pool = nn.MaxPool2d(2,2)
        self.flatten = nn.Flatten()
        self.fc = nn.Linear(16*13*13, 2)

    def forward(self, x):
        x = self.pool(torch.relu(self.conv(x)))
        x = self.flatten(x)
        x = self.fc(x)
        return x

# Create model
model = CNN()

# Dummy input (VERY IMPORTANT)
x = torch.randn(1, 1, 28, 28)

# Forward pass
output = model(x)

print("Model classifies image into categories like cat/dog")
print("Output:", output)
print(model)