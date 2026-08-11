import pandas as pd
student=pd.read_csv("output2.csv",index_col=0)
print(student)
(student.sort_values(by=["Name","Marks"],ascending=[True,False],inplace=True))  #sorted the dataframe by ascending names then by descending salary
print(student)