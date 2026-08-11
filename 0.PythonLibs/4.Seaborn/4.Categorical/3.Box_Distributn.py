# distributional categorical plot
# determines: minimum maximum first quartile(Q1) third quartile(Q3) and median of a dataset
#IQR: Q3-Q1
#Calculated Minimum: Q1-1.5(IQR)
#Calculated Maximum: Q3+1.5(IQR) 
#Outliers: values lesser than calculated min and greater than calculated max
import seaborn as sns 
import matplotlib.pyplot as plt
import plotly.express as px 
tips=sns.load_dataset('tips')

# shows distribution of one numeric col plotted with one categorical col 
# for axes level function SYNTAX: sns.boxplot(data=dfName,x='CatCol',y='NumCol')

sns.boxplot(data=tips,x='sex',y='total_bill')
plt.show()

# for figure level function SYNTAX: sns.catplot(data=dfName,x='CatCol',y='NumCol',kind='box')
sns.catplot(data=tips,x='sex',y='total_bill',kind='box')