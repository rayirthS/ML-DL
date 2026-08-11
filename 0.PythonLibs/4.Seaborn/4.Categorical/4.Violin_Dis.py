# box plot+ kde plot

import seaborn as sns 
import matplotlib.pyplot as plt
import plotly.express as px 
tips=sns.load_dataset('tips')
# for axes level function SYNTAX: sns.violinplot(data=dfName,x='CatCol',y='NumCol')
#sns.violinplot(data=tips,x='day',y='total_bill')

# for figure level function SYNTAX: sns.catplot(data=dfName,x='CatCol',y='NumCol',kind='violin')
sns.catplot(data=tips,x='day',y='total_bill',kind='violin',hue='sex',split=True)  #use parameter: split to merge x col and hue col into one
plt.show()