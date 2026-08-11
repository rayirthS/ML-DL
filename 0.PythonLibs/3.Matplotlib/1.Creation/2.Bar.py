import matplotlib.pyplot as plt
#SYNTAX: plt.bar(x,height,color='',label='')
product=['A','B','C','D']
sales=[1000,1500,800,1200]
plt.bar(product,sales,label='Sales 2025')  # similar as plt.plot instead here data is repped by bar graph
plt.xlabel('Product')
plt.ylabel('Total Sale')
plt.title('Product Sale comparison')
plt.legend()
plt.show()