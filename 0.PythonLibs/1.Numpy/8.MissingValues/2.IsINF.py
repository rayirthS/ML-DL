import numpy as np
a=np.array([1,2,3,np.inf,5,-np.inf])
print(np.isinf(a))
print(np.nan_to_num(a,posinf=1000,neginf=-1000))  #replaces posinf to 1000 and neginf to -1000
print(a[~np.isinf(a)])  #removes inf from array
