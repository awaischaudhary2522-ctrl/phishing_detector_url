import torch
import torch.nn as nn


class PhishingModel(nn.Module):
    def __init__(self):
        super().__init__()
        self.fc1 = nn.Linear(16, 24)
        self.fc2 = nn.Linear(24, 8)
        self.fc3 = nn.Linear(8, 1)

    def forward(self, x):
        result = torch.relu(self.fc1(x))
        result2 = torch.relu(self.fc2(result))
        final_result = self.fc3(result2)
        return final_result
