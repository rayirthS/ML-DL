import pandas as pd
data={
    "Name": ['Rishi','Mohan','Vinay','Ramesh','Shubh'],
    "Marks": [55,76,45,86,77],
    "Grade": ['C','B','D','A','B'],
}
roll=[1,2,3,4,5]
student=pd.DataFrame(data,index=roll)
print(student)