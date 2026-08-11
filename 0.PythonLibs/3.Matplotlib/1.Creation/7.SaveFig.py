import matplotlib.pyplot as plt
#SYNTAX: plt.savefig('loc.extension',dpi=300,bbox_inches='tight')
fig,ax =plt.subplots(1,2,figsize=(10,5))

ax[0].plot([1,2,3,4],[10,20,30,40],marker='o',label='line graph')
ax[0].set_title('Line graph subplot')
ax[0].set_xlabel('Days')
ax[1].set_xlabel('Days')
ax[0].set_ylabel('Sales')
ax[0].legend()

ax[1].set_ylabel('Sales')
ax[1].bar([1,2,3,4],[10,20,30,40],label='bar graph')
ax[1].set_title('Bar graph subplott')
ax[1].set_xlabel('Days')
ax[1].set_ylabel('Sales')
ax[1].legend()

fig.suptitle('Comparison of Line and Bar using SubPlots')
plt.tight_layout()
plt.savefig('subplot.png',dpi=300,bbox_inches='tight')
plt.show()