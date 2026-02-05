import matplotlib.pyplot as plt
import numpy as np
''''
x=np.array([2003,2004,2005,2006])
y=np.array([10,20,25,30])
plt.plot(x,y,marker=".",markersize=30,markerfacecolor="cyan",markeredgecolor="#1cd3fc",linestyle="solid",linewidth=4,color="#c2f300")

plt.show()
'''

x=np.array([2003,2004,2005,2006])
y1=np.array([10,20,25,30])
y2=np.array([5,15,20,25])
y3=np.array([2,12,18,22])

line_style=dict(marker=".",markersize=30,markerfacecolor="cyan",markeredgecolor="#1cd3fc",linestyle="solid",linewidth=4)
#here marker is shape of point, markersize is size of point, markerfacecolor is fill color of point, markeredgecolor is border color of point, linestyle is type of line, linewidth is thickness of line
plt.plot(x,y1,color="#002df3",**line_style)
plt.plot(x,y2,color="#f300c2",**line_style)
plt.plot(x,y3,color="#00f32d",**line_style)
#labels and title these are added after plotting the lines and before showing the plot 
plt.title("Customized Line Plot",fontdict={"fontsize":20,"fontweight":"bold","color":"#f34e00"})
plt.xlabel("Year",fontdict={"fontsize":15,"family":"Arial","fontweight":"bold","color":"#00f3a277"})
plt.ylabel("Values",fontdict={"fontsize":15,"family":"Arial","fontweight":"bold","color":"#f30059"})
plt.tick_params(axis="both",labelsize=12,color="#37f334")
#here axis is both x and y axis, labelsize is size of numbers on axis, color is color of numbers on axis
#here fontsize is for size of text, family is for font type, fontweight is for bold or normal and color is for color of text
plt.show()
