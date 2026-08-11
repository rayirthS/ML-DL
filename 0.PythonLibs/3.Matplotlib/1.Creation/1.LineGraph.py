import matplotlib.pyplot as plt
#SYNTAX: plt.plot(x,y,marker='',color='',label='')
Days=['Monday','Tuesday','Wednesday','Thursday','Friday']
Sales=[10,15,7,20,12]
plt.plot(Days,Sales,marker= 'o',label='weekly sales data')   #plotted the graph
plt.title('Sales this week')  #named the plot
plt.xlabel('Day of the week')   #labeled X axis
plt.ylabel('Sales per day')  #labeled Y axis
plt.legend()  #adds plot label defined within plt.plot
plt.grid()   #adds grid to the plot
plt.show()
