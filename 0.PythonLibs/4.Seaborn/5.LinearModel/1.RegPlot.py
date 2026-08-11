# used to plot a scatter plot and than fit linear regression of the data
# for axes level function use SYNTAX: sns.regplot(data=dfName,x='col',y='col')
import seaborn as sns 
import matplotlib.pyplot as plt
import plotly.express as px 
tips=sns.load_dataset('tips')
sns.regplot(data=tips,x='total_bill',y='tip')

# for figure level function use SYNTAX: sns.lmplot(data=dfName,x='col',y='col')
sns.lmplot(data=tips,x='total_bill',y='tip',hue='sex')  # can add hue parameter is lmplot but not in regplot
plt.show()