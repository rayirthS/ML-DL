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
student.loc[3,"Name"]="Suresh"  #updated the value of 3rd row of name col
student.loc[4,"Age"]=24   #updated the value of 4th row of age col
print(student)
student["Name"]=["Naman","Rajesh","Manoj","Kishor","Ashok"]  #updated entire rows of name col w/o using loc
print(student)