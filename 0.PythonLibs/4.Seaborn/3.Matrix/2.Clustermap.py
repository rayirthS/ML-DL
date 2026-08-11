import seaborn as sns 
import matplotlib.pyplot as plt
import plotly.express as px 
iris=px.data.iris()
print(iris)
# only exist in axes level function SYNTAX: sns.clustermap(dfName.iloc[[rows],[cols]])
sns.clustermap(iris.iloc[:,[0,1,2,3]])
plt.show()