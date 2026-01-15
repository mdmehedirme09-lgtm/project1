import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
plt.style.use('deeplearning.mplstyle')

x_train=np.array([1,2])
y_train=np.array([300,500])

m=len(x_train)

i=1
x_i=x_train[i]
y_i=y_train[i]

#print('(x^(i),y^(i))=',x_i,y_i)
#print(f'(x^(i),y^(i))=({x_i},{y_i})')


#plotting the data

#.plt.scatter(x_train,y_train,c='r',marker='o',s=100,edgecolors='k',linewidth=2,alpha=0.5)
#plt.title('House Price Prediction')
#plt.xlabel('Size of house (in 1000 sqft)')
#plt.ylabel('Price of house(in 1000`$)')

def compute_model_output(x,w,b):
    m=len(x)
    f_wb=np.zeros(m)


    for i in range(m):
        f_wb[i]=w*x[i]+b

    return f_wb


temp_f=compute_model_output(x_train,w=200,b=100) 
plt.plot(x_train,temp_f,c='b',linewidth=2,label='Our Prediction')
plt.scatter(x_train,y_train,c='r',marker='x',linewidth=2,s=100,label='Training Data')
plt.xlabel('Size of house (in 1000 sqft)')
plt.ylabel('Price of house(in 1000`$)')
plt.title('House Price Prediction')
plt.legend()
plt.show()