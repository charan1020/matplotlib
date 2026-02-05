#histogram is a graphical representation that organizes a group of data points into user-specified ranges. Similar in appearance to a bar graph, the histogram condenses a data series into an easily interpreted visual by taking many data points and grouping them into logical ranges or bins.
import matplotlib.pyplot as plt
import numpy as np
scores=np.random.normal(loc=80,scale=10,size=100)
#here loc is mean, scale is standard deviation, size is number of data points
scores=np.clip(scores,0,100)
plt.hist(scores,bins=10,color="lightgreen",edgecolor="black",alpha=0.7)
#here bins is number of bars, edgecolor is color of bar edges, alpha is transparency of bars
plt.title("Exam Scores")
plt.xlabel("Scores")
plt.ylabel("Number of students")
plt.show()