import pandas as pd
data={
    "Name": ['Rishi','Mohan','Vinay','Ramesh','Shubh'],
    "Age": [21,22,20,19,20],
    "Marks": [55,76,45,86,77],
    "Grade": ['C','B','D','A','B'],
}
roll=[1,2,3,4,5]
student=pd.DataFrame(data,index=roll)
print(student)
name=student["Name"]  #selecting single col gives a series
subset=student[["Name","Age"]]  #selecting multiple cols by passing them in a list gives a df
print(name)
print(subset)
