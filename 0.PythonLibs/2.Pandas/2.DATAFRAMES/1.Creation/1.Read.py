import pandas as pd
df1= pd.read_csv("file_path.csv",encoding="utf8")   #reads csv files and converts it to a dataframe file address is passed as a string
df2=pd.read_excel("file_path.xlsx")   #reads xlsx files and converts it to dataframe 
df3=pd.read_json("file_path.json")   #reads json files and converts it to dataframe
# IF AN ENCODING ERROR IS ENCOUNTERED USE EITHER OF THE "LATIN1" OR "UTF-8" ENCODING TYPES TO SOLVE IT
