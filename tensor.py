import torch
import numpy as np
#device=torch.device("cpu")
#print(torch.__version__)

real=torch.ones(2,2)
print(real)
real=real*2
real=real.pow(2)
print(real)
ima=torch.randn(2,2)

x=torch.complex(real,ima)


"""
print(torch.is_complex(x))
x=torch.tensor([[1.,1.,1.],[1.,1.,1.]],requires_grad=True) 
y=torch.tensor([[1.,2.,1.],[2.,1.,1.]],requires_grad=True)
out=x.pow(3).sum() #In theory this return the sum of x_ij**3, it0s a scalar
sumatorie=x.pow(2).sum()
sumatorie.backward()

print(x.grad)

out.backward() #computes the gradient of out respect x, why x? the link. 


print(x.grad) #What? In some way out and x are connected

"""

#uni=torch.tensor([[1]])
#print(uni.item())



import torch
import numpy as np

x=torch.tensor([1.0,0.5,0.2,0.123])
y=torch.tensor([[[1.0,0.],[1.0,0.]],[[.1,.1],[0.1,0.1]]]) # a cube
z=torch.randn(5,2,1,4,2,3) #I mean the cell is the last two. How many matrices exist then? The mult of the another.
print(z.ndim)
print(z.shape[2:]) 


class torchi():
    def __init__(self,tensor):
        self.tensor=tensor
    def mdim(self):
        print(f"La dimension es {self.tensor.shape[1]}")
    def mostrar(self): #avaible for two dimension
        for i in range(self.tensor.shape[1]):
            for j in range(self.tensor.shape[0]):
                print(self.tensor[i][j],end=" ")
            print()
    def adjoint(self):
        adj=torch.adjoint(y)
        return 1
    def arcos(self):
        arc=torch.arccos(x)

#tensor1=torchi(x)
#tensor1.mdim()
#tensor2=torchi(y)
#tensor1.mostrar()



"""
M=torch.rand(2,2)
batch1=torch.randn(1,2,2)
batch2=torch.randn(1,2,2)
#print(M,batch1,batch2)
A=torch.rand(2,2)
B=torch.rand(2,2)
C=A@B

#print(torch.addbmm(M,batch1,batch2)) #addbmm add batch matrix matrix 


"""
import matplotlib.pyplot as plt
import numpy as np
import torch    

ran=torch.rand(4) #rand uniformal distribution, between 0 and 1 
nor=torch.randn(4) #normal distribuition mu=0, std=1
matrix=torch.empty(3,3) #matrix with random values initialized
matrix=matrix.uniform_(-3,3) #uniform between -3 (x) and 3 (y)

eyo=torch.eye(3)
print(eyo)
vector=torch.tensor([1.,2.,4.,5.6]) #diag is interesting because the output also depends on the type of the input, if it's matrix or vector
dete=torch.diag(vector)
print(torch.det(dete))


"""
l=lambda x: x*10 #lambita>def
i=np.eye(6)
print(i)

diai=np.diag(i)
print(diai)

dia=np.diag([1,2,3],)
print(dia)
det=vander[1:]
det=det.T

print(det)
print(np.linalg.det(det))
vander=np.vander([1,2,3,4])
print(np.linalg.det(vander))
mean=np.mean(v) 
deviation=np.std(v) #stdv standar deviat
 
print(mean,deviation)


v=np.random.normal(5,1,4000)#min,max,size
#v=np.random.normal(5,1,40) #mean mu, sigma standard deviation, size
plt.hist(v,bins=50,density=True,alpha=0.6,color='red',edgecolor='black')
plt.axvline(3,color='green',linestyle='dashed',linewidth=1,label=f'Eso {v[2]:.2f}')
plt.title("HISTOGRAMA")
plt.xlabel("Value")
plt.ylabel("Density")
plt.legend()
plt.grid(True)
plt.show()
"""



import torch

#unsqueeze??

"""
x=torch.linspace(0,1,100)
print(x.shape)
x=x.unsqueeze(0)
print(x)
print(x.shape)
"""

y=torch.ones(2,2)
print(y.shape[1])
print(y.unsqueeze(1))
