#scatter graph is a type of plot that displays values for typically two variables for a set of data.
import matplotlib.pyplot as plt
import numpy as np
x1=np.array([0,1,1,2,3,4,5,6,7,7,8])
y1=np.array([55,60,65,62,68,70,75,78,82,85,87])
x2=np.array([0,1,2,2,3,4,5,6,7,8,8])
y2=np.array([50,58,65,70,72,78,83,88,90,92,95])
plt.scatter(x1,y1,color="skyblue",alpha=0.7,s=200,label="class A")
plt.scatter(x2,y2,color="lightcoral",alpha=0.7,s=200,label="class B")

#here color is color of points, alpha is transparency of points, s is size of points
plt.title("Text Scores")
plt.xlabel("Hours Studied")
plt.ylabel("Scores Obtained")
plt.legend()# here legend is used to show which color represents which class
plt.show()