import pandas as pd
data={
    "Name": ['Rishi','Mohan','Vinay','Ramesh','Shubh'],
    "Age": [21,22,20,23,20],
    "Marks": [55,76,45,86,77],
    "Grade": ['C','B','D','A','B'],
}
roll=[1,2,3,4,5]
student=pd.DataFrame(data,index=roll)
print(student)
student.drop(columns=["Grade","Marks"],inplace=True)  #removed two columns from the database
print(student)