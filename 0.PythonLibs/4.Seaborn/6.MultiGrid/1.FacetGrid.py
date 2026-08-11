# creates facet grids first and stores in an object, than maps different axes level plots onto it
# figure level functions create their own facet grids internally hence have parameters: row='' and col=''
# SYNTAX: g= sns.FacetGrid(dfName, row='', col='')
#SYNTAX: g.map(sns.axeslvplot, x='col', y='col')

import seaborn as sns 
import matplotlib.pyplot as plt
import plotly.express as px 

tips=sns.load_dataset('tips')
g=sns.FacetGrid(tips,row='day',col='time')  # creates facet objects and stores it if we apply plt.show here it will just return no. of blank grids 
g.map_dataframe(sns.boxplot,x='sex',y='total_bill',hue='smoker',palette='Set2') # creates the specified type of plots in every grid hue pm also needs a plte pm
g.add_legend()
plt.show()