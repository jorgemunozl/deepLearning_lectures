import numpy as np
import torch
import torch.nn as nn
import torch.optim as optim

class sencillo(nn.Module):
    def __init__(self):
        super(sencillo,self).__init__()
        self.fc1=nn.Linear(200,300)
        self.fc2=nn.Linear(128,64)
        self.fc3=nn.Linear(64,23)
    def forward(self,x):
        x=torch.relu(self.fc1(x))
        x=torch.relu(self.fc2(x))
        x=self.fc3(x)

tilin=sencillo()
criterion=nn.CrossEntropyLoss() 
optimizador_de_tilin=optim.SGD(tilin.parameters(),lr=0.01)


"""
data=[[1,2],[2,3]]
numpy=np.array(data)
print(type(numpy))
torchi=torch.tensor(data)
print(type(torchi))
"""