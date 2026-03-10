import torch
from torch.utils.data import Dataset

class SimpleDataset(Dataset):

    def __init__(self):
        self.x = torch.tensor([[1.0],[2.0],[3.0],[4.0]])
        self.y = torch.tensor([[3.0],[5.0],[7.0],[9.0]])  # y = 2x + 1

    def __len__(self):
        return len(self.x)

    def __getitem__(self, idx):
        return self.x[idx], self.y[idx]
    
    
    
from torch.utils.data import DataLoader

dataset = SimpleDataset()

for x, y in dataset:
    print(x, y)

loader = DataLoader(
    dataset,
    batch_size=2,
    shuffle=True
)

import torch.nn as nn
import torch.optim as optim

model = nn.Linear(1,1)

criterion = nn.MSELoss()
optimizer = optim.SGD(model.parameters(), lr=0.01)

for epoch in range(100):

    for x_batch, y_batch in loader:

        y_pred = model(x_batch)

        loss = criterion(y_pred, y_batch)

        optimizer.zero_grad()
        loss.backward()
        optimizer.step()