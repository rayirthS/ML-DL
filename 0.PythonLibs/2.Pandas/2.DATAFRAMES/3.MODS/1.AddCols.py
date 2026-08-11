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
student["Branch"]=["CSE","IT","MEC","PIE","SE"]  #added one col with 5 rows at the end position
print(student)
student.insert(4,"AVG_SAL",[21,18,15,10,19])  # added one col at a specific location in the dataframe
print(student)