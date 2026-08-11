# relational(scatter) categorical plot
# Categoricsl scatterplot with one axis as numeric and one as categoric(words:sunday monday etc)
import seaborn as sns 
import matplotlib.pyplot as plt
import plotly.express as px 
tips=sns.load_dataset('tips')
# for axes level function SYNTAX: sns.stripplot(data=dfName, x='Cat_col', y='Num_col')
sns.stripplot(data=tips,x='day',y='total_bill')

#for figure level function SYNTAX: sns.catplot(data=dfName, x='Cat_col', y='Num_col' ,kind='strip')
sns.catplot(data=tips,x='day',y='total_bill',kind='strip')
plt.show()