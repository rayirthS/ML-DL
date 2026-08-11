import seaborn as sns 
import matplotlib.pyplot as plt
import plotly.express as px 
gap=px.data.gapminder()
India_df=gap[gap['country']=='India']
print(India_df)

#for axes level function: SYNTAX: sns.lineplot(data=dfName,x='col',y='col')
sns.lineplot(data=India_df,x='year',y='lifeExp')
plt.show()

#for figure level function: SYNTAX: sns.relplot(data=dfName,x='col',y='col',kind='line')
sns.relplot(data=India_df,x='year',y='lifeExp',kind='line')

temp_df=gap[gap['country'].isin(['India','Pakistan','China'])]
sns.relplot(data=temp_df,x='year',y='lifeExp',kind='line',hue='country')
plt.show()
