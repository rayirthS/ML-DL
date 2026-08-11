import numpy as np
a=np.array([1,2,3,np.nan,4])
print(np.isnan(a))
print(np.nan_to_num(a,nan=5))  # replaces the nan value with 5
print(a[~np.isnan(a)])  # removes the nan value out of the array
