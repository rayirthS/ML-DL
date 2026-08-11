# relational(scatter) categorical plot
# similar to strip plot just gives an additional distribution of data
import seaborn as sns 
import matplotlib.pyplot as plt
import plotly.express as px 
tips=sns.load_dataset('tips')
# for axes level function SYNTAX: sns.swarmplot(data=dfName, x='Cat_col', y='Num_col')
sns.swarmplot(data=tips,x='day',y='total_bill')

#for figure level function SYNTAX: sns.catplot(data=dfName, x='Cat_col', y='Num_col' ,kind='swarm')
sns.catplot(data=tips,x='day',y='total_bill',kind='swarm')
plt.show()