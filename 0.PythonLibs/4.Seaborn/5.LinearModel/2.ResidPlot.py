# prediction error in linear regression
# an axes level function SYNTAX: sns.residplot(data=dfName,x='col',y='col')
import seaborn as sns 
import matplotlib.pyplot as plt
import plotly.express as px 
tips=sns.load_dataset('tips')
sns.residplot(data=tips,x='total_bill',y='tip')
plt.show()