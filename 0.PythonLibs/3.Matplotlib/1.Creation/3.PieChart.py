import matplotlib.pyplot as plt
#SYNTAX: plt.pie(values,color='',labels=x,autopct='%f%%')
regions=['North','South','East','West']
revenue=[3000,2000,1500,1000]
plt.pie(revenue,labels=regions,autopct='%1.1f%%')
plt.title('Revenue contribution by region')
plt.show()