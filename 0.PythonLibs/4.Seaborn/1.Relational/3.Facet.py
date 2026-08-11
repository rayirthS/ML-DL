# works only with figure level function i.e. with relplot and not with scatter/lineplot
import seaborn as sns 
import matplotlib.pyplot as plt
import plotly.express as px 
tips=sns.load_dataset('tips')
print(tips)

# uses 'row' and 'col' to make multiple graphs based on the type of column provided  row mean up and down graph and col means side by side graph
# SYNTAX:s ns.relplot(......row='col',col='col')

sns.relplot(kind='scatter',data=tips,x='total_bill',y='tip',row='smoker',col='sex')
plt.show()

# use col_wrap= value inside relplot function if the number of columns under col is too much to be diplayed side by side
# SYNTAX sns.relplot(.......col='col',col_wrap=value) 