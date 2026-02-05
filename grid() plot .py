#grid lines are used to improve readability of the plot by providing reference lines across the plot area.
import matplotlib.pyplot as plt
import numpy as np
x=[1,2,3,4,5]
y=[5,10,15,20,25]
plt.grid(axis="y",linewidth=2,color="#00f3a277",linestyle="dashed")
plt.plot(x,y)
plt.show()