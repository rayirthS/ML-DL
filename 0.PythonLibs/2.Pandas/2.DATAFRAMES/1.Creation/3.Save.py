import pandas as pd
data={
    "Name": ['Rishi','Mohan','Vinay','Ramesh','Shubh'],
    "Marks": [55,76,45,86,77],
    "Grade": ['C','B','D','A','B'],
}
roll=[1,2,3,4,5]
student=pd.DataFrame(data,index=roll)
print(student)
student.to_csv("output.csv")  #converts and saves as csdv file
student.to_json("output2.json")  #converts and saves as json file
student.to_excel("output3.xlsx")  #converts and saves as excel file
# to save without index use index=false 