import pandas as pd
data={
    "Name": ['Rishi',None,'Vinay','Ramesh','Shubh'],
    "Age": [21,None,20,23,20],
    "Marks": [55,None,45,86,77],
    "Grade": ['C',None,'D','A','B'],
}
roll=[1,2,3,4,5]
student=pd.DataFrame(data,index=roll)
print(student)
print(student.isnull())
student.dropna(axis=0,inplace=True)  #drops rows having missing values in it axis=1 drops cols having missing values in it
print(student)
