# series from list

import pandas as pd
country=["India","Pakistan","Bangladesh","Nepal","Bhutan"]  # creating series with default index
series=pd.Series(country)
print(series)

Name=["Rishi","Aman","Rahul","Harsh"]
RollNo=[1,2,3,4]
Class=pd.Series(Name,index=RollNo)   # creating series with custom index 
print(Class)

