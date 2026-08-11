# plots used to compare data between a categorical col eg: total bill(num) between sex(cat)
import seaborn as sns 
import matplotlib.pyplot as plt
import plotly.express as px 
tips=sns.load_dataset('tips')

# for axes level function SYNTAX: sns.barplot(data=dfName,x='CatCol',y='NumCol')
#sns.barplot(data=tips,x='sex',y='total_bill')

# for figure level function SYNTAX: sns.catplot(data=dfName,x='CatCol',y='NumCol',kind='violin')
sns.catplot(data=tips,x='sex',y='total_bill',kind='bar',errorbar=None)  # use parameter: errorbar to change or remove errorbars
plt.show()
