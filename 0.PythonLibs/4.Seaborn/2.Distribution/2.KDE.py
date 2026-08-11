import seaborn as sns 
import matplotlib.pyplot as plt
import plotly.express as px 
tips=sns.load_dataset('tips')

# for axes level function SYNTAX: sns.kdeplot(data=dfName,x='col')
sns.kdeplot(data=tips,x='total_bill',)
plt.show()

# for figure level function SYNTAX: sns.displot(data=dfName,x='col',kind='kde')
sns.displot(data=tips,x='total_bill',kind='kde')