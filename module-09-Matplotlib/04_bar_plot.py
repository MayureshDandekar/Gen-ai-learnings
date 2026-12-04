import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

children = [10,20,40,30,25]
colours = ['black', 'blue', 'yellow', 'pink', 'orange']

plt.bar(colours, children) 
# plt.barh(colours, children) 
plt.grid()
plt.show()

# 'bar' plot can be plot for univariate and bivariate and use with (categorical (x axis) & Numeric (y axis)) columns
# 'barh' plots the graph horizontally 
