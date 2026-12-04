## Right way to write code
## DRY rulled followed in this code using loop and creating a independent variable 
import pandas as pd
import matplotlib.pyplot as plt

batsman_runs = pd.read_csv('data/sharma-kohli.csv')

line_style = 'dashdot'
line_width = 6
marker_style = 'o'
marker_size = 5

# Column name -> line color. Add a batsman here and the loop handles the rest.
batsmen_colors = {'RG Sharma': 'black', 'V Kohli': 'red'}

for batsman, color in batsmen_colors.items():
    plt.plot(batsman_runs['index'], batsman_runs[batsman],
             color=color, linestyle=line_style, linewidth=line_width,
             marker=marker_style, markersize=marker_size, label=batsman)

plt.title('Virat Kohli Vs Rohit Sharma Career Comparison')
plt.xlabel('Seasons')
plt.ylabel('Runs Scored')
plt.legend()
plt.show()



###clours(hex) and line(style and width) and marker(size)###

# "color" : gives us flexibility to choose the colour of line of paritcular coloumn 
# "hex code" : we can use hex code to get our choice colour
# "linestyle" : use to choose the graph line style in ' solid, dashed, dotted, dashdot '
# "linewidth" : use to control the width/thickness of the line
# "marker" : use to mark the exact position as per data
# "markersize" : use to set the size of the marker
# 'label' : use to name the line to it belongs
# 'legend' : without this call label will not appearn in graph also use 'loc' we can set the position of labels
# 'grid' : use to apply grid on plot 



import pandas as pd 
import matplotlib.pyplot as plt 

batsman_runs = pd.read_csv('data/sharma-kohli.csv')

# print(batsman_runs) ## printing the data stored in batsman dataframe
line_style = 'dashdot'
line_width = 6
mark_style = 'o'
mark_size = 5
plt.plot(batsman_runs['index'],batsman_runs['RG Sharma'], color = 'black', linestyle = line_style, linewidth =line_width, marker = mark_style, markersize = mark_size, label = 'RG Sharma') # first argument represents "x" axis and second represents "y" axis
plt.plot(batsman_runs['index'], batsman_runs['V Kohli'], color = 'red', linestyle = line_style, linewidth = line_width, marker = mark_style, markersize = mark_size, label = 'Virat Kohli')  # can plot graph with multiple columns 

plt.title('Virat Kohli Vs Rohit Sharma Career Comparison') # can give "Title" to the ploted graph
plt.xlabel('Seasons') # naming the X-axis
plt.ylabel('Runs Scored') # naming the Y-axis
plt.legend(loc = 'lower right') 
plt.grid() 
plt.show()