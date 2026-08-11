import matplotlib.pyplot as plt
#SYNTAX: plt.scatter(x,y,label='',color='',marker='')
hours_studied=[1,2,3,4,5,6,7,8]
exam_scores =[50,55,60,65,70,75,80,85]
plt.scatter(hours_studied,exam_scores,label='student data',color='blue',marker='o')
plt.scatter([1,2,3,4,5,6,7,8],[42,51,58,62,67,71,75,80],label='Student data2',color='orange',marker='^')
plt.xlabel('Hours Studied')
plt.ylabel('Exam Scores')
plt.title('Study time and  Scores Relation')
plt.legend()
plt.grid()
plt.show()