import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# x = np.linspace(-10,10, 50) # gives '50' random value from -10 to 10 
# y = 10*x +3 + np.random.randint(0,300,50) 
# plt.scatter(x,y)
# plt.show()


batter_stats = pd.read_csv('data/batter.csv')
batter_stats = batter_stats.head(50)

plt.scatter(batter_stats['avg'], batter_stats['strike_rate'], color = 'black', marker = '*' , s=batter_stats['runs'])
plt.title('Average and Strike Rate analysis of top 50 batsman')
plt.xlabel('Avg')
plt.ylabel('SR')
plt.show()

# 's' : this third parameter is use to have the size according our data size
# 'c' : this parameter is use to color per dot accordint our data

# plt.plot is much faster then scatter plotting with huge data sets
# we can also draw a scatter plot using plt.plot with following parameters
# 'o' & 'linewidth=0' & 'linestyle='None' these two parameter get us only dots on graph but dont have choice to size dot indivisually

