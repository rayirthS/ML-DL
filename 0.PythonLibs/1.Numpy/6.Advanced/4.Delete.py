import numpy as np
a=np.arange(1,7).reshape(2,3)
print(a)
print(np.delete(a,0,axis=0))  #removes 1st row
print(np.delete(a,1,axis=1))  #removes 2nd col