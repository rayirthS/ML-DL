import pandas as pd
student=pd.read_csv("output2.csv",index_col=0)
grouped=student.groupby(["Age","Name"])["Marks"].mean()  #grouped by age and name and then used aggreagte function
print(grouped)