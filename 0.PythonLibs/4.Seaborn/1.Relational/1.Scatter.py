import seaborn as sns 
import matplotlib.pyplot as plt
import plotly.express as px 
tips=sns.load_dataset('tips')
print(tips)

# An axes level function
#SYNTAX: sns.scatterplot(dfName,x='col',y='col',hue='col',style='col')
sns.scatterplot(data=tips,x='total_bill',y='tip',hue='sex',style='time')
plt.show()

# For figure level function use: SYNTAX: sns.relplot(data=dfName, x='col', y='col', kind='scatter',hue='col',style='col')
sns.relplot(data=tips, x='total_bill', y='tip', kind='scatter',hue='sex',style='time')

# Here x label y label and legend are automatically fetched by the col name unlike matplotlib legend is fetched by hue