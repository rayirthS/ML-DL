import seaborn as sns 
import matplotlib.pyplot as plt
import plotly.express as px 

# for axes level function: SYNTAX:  sns.histplot(data=dfName, x='col', bins=no.of_bins)
tips=sns.load_dataset('tips')
print(tips)
sns.histplot(data=tips,x='total_bill')

# for figure level function: SYNTAX:  sns.displot(data=dfName, x='col', bins=no.of_bins, kind='hist')
sns.displot(data=tips,x='total_billl',kind='hist')