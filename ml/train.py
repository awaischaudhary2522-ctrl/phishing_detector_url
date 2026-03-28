from ml.dataset import X_train, X_test, y_train, y_test
from ml.model import PhishingModel
from sklearn.preprocessing import StandardScaler
import torch
import torch.nn as nn
import joblib


model = PhishingModel()
y_train_t = torch.tensor(y_train.values, dtype=torch.float32).unsqueeze(1)
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_train_t = torch.tensor(X_train_scaled, dtype=torch.float32)

pos_weight = torch.tensor([428103 / 223088])
loss_fn = nn.BCEWithLogitsLoss(pos_weight=pos_weight)
optimizer = torch.optim.Adam(model.parameters(), lr=0.001)

for epoch in range(1001):        # repeat 1000 times
    optimizer.zero_grad()        # reset gradients
    output = model(X_train_t)      # forward pass
    loss = loss_fn(output, y_train_t)  # calculate error
    loss.backward()              # backprop
    optimizer.step()             # update weights
    if epoch % 100 == 0:
        print(f"Epoch {epoch}, Loss: {loss.item():.4f}")
torch.save(model, "model.pth")
joblib.dump(scaler, "ml/scaler.pkl")
