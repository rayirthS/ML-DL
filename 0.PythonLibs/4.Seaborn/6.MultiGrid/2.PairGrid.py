import seaborn as sns 
import matplotlib.pyplot as plt
import plotly.express as px 

iris=sns.load_dataset('iris')
#sns.pairplot(data=iris)   # used to plot graphs between every 2 num cols of the dataset

# in pairplot, diagonal plots(plots with same x and y) are histograms and non diags are scatter pairgrid lets us customise that
# SYNTAX: g=sns.PairGrid(data=dfName)
# SYNTAX: g.map_diag(axeslvplot1)
# SYNTAX: g.map_offdiag(axeslvplot2)

g=sns.PairGrid(data=iris,hue='species')  # creates a facet grid based on the number of pairs of the numeric col of dataset
# use parameter vars=['','',''] to restrict no of cols available for pair

g.map_diag(sns.kdeplot)  # maps diagonal plots on the grid
g.map_offdiag(sns.scatterplot) # maps non diagonal plots on the grid
g.add_legend()
plt.show() 
# use SYNTAX: g.map_upper(axeslvplot1) and g.map_lower(axeslvplot2) to map different kind of plots above and below the diagonals 