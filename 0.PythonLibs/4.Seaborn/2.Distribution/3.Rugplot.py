# Used with other graphs, draws ticks along x and y axis
# used to show density of data on a scale
import seaborn as sns 
import matplotlib.pyplot as plt
import plotly.express as px 
tips=sns.load_dataset('tips')
sns.displot(data=tips,x='total_bill',kind='kde')
sns.rugplot(data=tips,x='total_bill')    # cant be used as a figure level function
plt.show()