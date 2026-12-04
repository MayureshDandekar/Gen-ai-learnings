import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

price = [45000, 47000, 56000, 54000, 50000,5000000]
year = [2015, 2016, 2017, 2018, 2019, 2020]

plt.plot(year,) # first position of argument is for x axis and second for y axis
plt.xticks(year)
plt.ylim(0,100000)
plt.xlim(2018,2020)
plt.show() 


# 'xticks' : use to round off the value on x axis
# 'x/ylim' : use to view a plot of our required range 

                                    ##IMP## 
## Univariate, bivariate, and multivariate describe how many variables you are analyzing  ##
## while 2D graphs are simply the flat canvas (X and Y axes) you use to display all three ##
