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
#student['Age'].fillna(student['Age'].mean(),inplace=True)                                  #used to fill one col at a time
student.fillna({'Age':student['Age'].mean(),'Marks':student['Marks'].mean()},inplace=True)  #used to fill multiple cols at a time
print(student)                                                                              #this is the better way suggested by python
