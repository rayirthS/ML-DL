import pandas as pd
Marks={
    'maths':23,
    'science':34,
    'english':19,
    'evs':23
} 
marks=pd.Series(Marks) 
print(marks.size)  # calculates size of series (number of entries in the series)
print(marks.dtype)  # defines the type of variable in the series 
print(marks.is_unique)  # returns if every value in the series is unique or not (TRUE/FALSE)
print(marks.index)  # returns an "index object" which stores the index of the series
print(marks.values)  # returns a numpy array which stores the values of the series