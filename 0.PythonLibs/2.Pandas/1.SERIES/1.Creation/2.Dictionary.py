import pandas as pd
Marks={
    'maths':23,
    'science':34,
    'english':19,
    'evs':45
} 
marks=pd.Series(Marks)   # here key are index and values are the data of the series
print(marks)