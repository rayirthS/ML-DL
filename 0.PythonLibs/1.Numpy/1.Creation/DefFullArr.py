#full_func np.full(shape, value)  //(3,2) for 1D and ([3,3],2) for 2D heere 3 is the size and 2 is the filler value
import numpy as np
arr=np.full(3,2)
print (arr)
arr2=np.full([3,3],2)
print(arr2)