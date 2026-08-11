import seaborn as sns 
import matplotlib.pyplot as plt
import plotly.express as px 
gap=px.data.gapminder()
pivot=gap.pivot(index='country',columns='year',values='lifeExp')
print(pivot)

# only exist in axes level function SYNTAX: sns.heatmap(dfName,annot=True)  annot is used to display number inside the boxes
sns.heatmap(pivot,annot=True)

# plotting countries only in europe
pivot2=gap[gap['continent']=='Europe'].pivot(index='country',columns='year',values='lifeExp')
print(pivot2)
sns.heatmap(pivot2,annot=True,linewidths=0.5)   # use parameter 'linewidth' to include spaces b/w boxes and use 'cmap'to change colors
plt.show()