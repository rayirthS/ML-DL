import numpy as np
arr=np.arange(1,12)  # 1d array
arr2=np.insert(arr,2,34)  #i nserted 34 at index 2
print(arr)
print(arr2)

arr3=np.arange(1,13).reshape(3,4)  # CREATED a multidim array
print(arr3)

arr4=np.insert(arr3,1,[10,11,12,13],axis=0)  #ADDED ROW with 10,11,12,13
print(arr4)

arr5=np.insert(arr3,1,[10,11,12],axis=1)  #ADDED COL with 10,11,12
print(arr5)

arr6=np.insert(arr3,1,[10,11,12,13],axis=None)  #ADDED to raveled(flatenned) array
print(arr6)