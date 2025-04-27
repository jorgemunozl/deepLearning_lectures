import torch
import torch.nn as nn
import torch.optim as optim
import matplotlib.pyplot as plt


x=torch.linspace(-10,10,10).unsqueeze(1)
y=x**3-x**2+9*x
funci=lambda x: x**3-x**2+9*x



class aprendeFunction(nn.Module):
    def __init__(self):
        super().__init__()
        self.net=nn.Sequential(
            nn.Linear(1,64),
            nn.ReLU(),
            nn.Linear(64,64),
            nn.ReLU(),
            nn.Linear(64,1)
        )
    def forward(self,x):
        return self.net(x)


model=aprendeFunction()

model.load_state_dict(torch.load('model.pth'))

model.eval()

prediccion=model(torch.tensor([2.]))
print(prediccion,funci(2.),prediccion-funci(2.))


"""
loss_fn=nn.MSELoss()
optimizer=optim.Adam(model.parameters(),lr=0.01)

for epoch in range(1000):
    pred = model(x)
    loss = loss_fn(pred,y)
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()
    if epoch%100==0:
        print(epoch,loss.item())
model.eval()
x_pred=torch.linspace(-15,15,1000).unsqueeze(1)
with torch.no_grad():
    y_pred=model(x_pred)

plt.plot(x.numpy(),y.numpy(),label='True Function')
plt.plot(x_pred.numpy(),y_pred.numpy(),label='Prediction',color='green')
plt.legend()
plt.show()
torch.save(model.state_dict(),'model.pth')
"""