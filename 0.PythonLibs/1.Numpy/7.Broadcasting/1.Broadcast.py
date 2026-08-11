import numpy as np
prices=np.array([100,200,300,400])
discount=10
newPrices=prices-((discount/100)*prices)
print(newPrices)
print(0.8*prices) #for 20% discount

