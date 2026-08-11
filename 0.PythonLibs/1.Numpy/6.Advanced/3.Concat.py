import numpy as np
arr=np.arange(1,5).reshape([2,2])
arr2=np.arange(6,10).reshape([2,2])
print(np.concatenate([arr,arr2],axis=0))  # add rows
print(np.concatenate([arr,arr2],axis=1))  # add cols
print(np.concatenate([arr,arr2],axis=None))  # adds to flatenned version of array