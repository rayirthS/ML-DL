import matplotlib.pyplot as plt
#SYNTAX: plt.hist(data,bins=number_of_bins,color='',edgecolor='')
scores=[11,45,67,78,87,98,90,14,16,76,56,43,54,23,19,17,54,32,22,27]
plt.hist(scores, bins=7,color='purple', edgecolor='black')
plt.xlabel('Score Range')
plt.ylabel('Number of student')
plt.title('score distribution of students')
plt.show()
# height of bar is frequency of values in that range