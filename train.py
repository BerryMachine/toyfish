import torch
import torch.nn as nn
import torch.optim as optim

from main import toyNN
from main import board_to_tensor

def train():

    print("running...")
    model = toyNN(input_channels=18)
    loss_fn = nn.MSELoss() #MSE
    optimizer = torch.optim.Adam(model.parameters(), lr=0.001)

    BATCH_SIZE = 32
    NUM_EPOCHS = 50

    X_batch = 
    y_batch = 

    model.train() 

    for epoch in range(NUM_EPOCHS):
        y_pred = model(X_batch)

        loss = loss_fn(y_pred, y_batch)
        
        optimizer.zero_grad()
        
        loss.backward()
        
        optimizer.step()

        if (epoch + 1) % 10 == 0:
            print(f"Epoch [{epoch+1}/{NUM_EPOCHS}], Loss: {loss.item():.4f}")

    print("Training complete.")
    
    MODEL_PATH = "toyNN.pth"
    torch.save(model.state_dict(), MODEL_PATH)
    print(f"Model weights saved to {MODEL_PATH}")

# train()