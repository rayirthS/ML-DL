import pandas as pd
student=pd.read_csv("output2.csv",index_col=0)
avg_marks=student['Marks'].mean()
avg_age=student['Age'].mean()
print(avg_marks)
print(avg_age)
