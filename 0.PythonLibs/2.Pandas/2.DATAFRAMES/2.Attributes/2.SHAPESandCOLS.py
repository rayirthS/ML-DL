import pandas as pd
data={
    "Name": ['Rishi','Mohan','Vinay','Ramesh','Shubh'],
    "Age": [21,22,20,19,20],
    "Marks": [55,76,45,86,77],
    "Grade": ['C','B','D','A','B'],
}
roll=[1,2,3,4,5]
student=pd.DataFrame(data,index=roll)
print(student.shape)  #displays number of rows and cols respectively
print(student.columns) #displays the cols
# number of entries is rows and number of parameter or data type is cols