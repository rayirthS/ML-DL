import matplotlib.pyplot as plt
#SYNTAX: fig,ax= plt.subplots(n_row,n_col,figsize=(width,height) 
#SYNTAX: ax[0].plot(x,y)
#SYNTAX: ax[0].set_title(''); ax[0].set_xlabel(''); ax[o].set_ylabel(''); ax[0].legend etc
#SYNTAX: ax[1].bar(z,w)
#SYNTAX: ax[1].set_title(''); ax[1].set_xlabel(''); ax[1].set_ylabel(''); ax[1].legend etc

fig,ax =plt.subplots(1,2,figsize=(10,5))

ax[0].plot([1,2,3,4],[10,20,30,40],marker='o',label='line graph')
ax[0].set_title('Line graph subplot')
ax[0].set_xlabel('Days')
ax[1].set_xlabel('Days')
ax[0].set_ylabel('Sales')
ax[0].legend()     #displays legend for the first graph

ax[1].set_ylabel('Sales')
ax[1].bar([1,2,3,4],[10,20,30,40],label='bar graph')
ax[1].set_title('Bar graph subplott')
ax[1].set_xlabel('Days')
ax[1].set_ylabel('Sales')
ax[1].legend()    #displays legend for the second graph

fig.suptitle('Comparison of Line and Bar using SubPlots')   #sets a title for the complete canvas
plt.tight_layout()
plt.show()