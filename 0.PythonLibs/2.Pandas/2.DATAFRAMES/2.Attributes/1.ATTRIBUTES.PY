import pandas as pd
data={
    "Name": ['Rishi','Mohan','Vinay','Ramesh','Shubh'],
    "Age": [21,22,20,19,20],
    "Marks": [55,76,45,86,77],
    "Grade": ['C','B','D','A','B'],
}
roll=[1,2,3,4,5]
student=pd.DataFrame(data,index=roll)
print(student.head(2))  #displays top 2 cols of the dataset default is 5
print(student.tail(2))  #displays bottom 2 cols of the dataset default is 5 
print(student.sample()) #displays random cols of the dataset
print(student.info())   #displays a summary of the dataset
print(student.describe()) #displays a numerical summary of the dataset