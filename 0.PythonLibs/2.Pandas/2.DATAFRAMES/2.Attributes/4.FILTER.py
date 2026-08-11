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
highmarks=student[student["Marks"]>50]  #filter based of 1 condition on 1 col
print(highmarks)
marksnage=student[(student["Marks"]>50)&(student["Age"]<22)]  #filter by 2 condition on 2 separate cols
print(marksnage)