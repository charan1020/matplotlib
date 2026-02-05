#bar chart is used to represent categorical data with rectangular bars with heights or lengths proportional to the values that they represent.
import matplotlib.pyplot as plt
import numpy as np
categories=np.array(["Grains","Vegetables","Fruits","Dairy","Meat","Seafood"])
values=np.array([4,3,2,5,3,1])
plt.bar(categories,values)
#plt.barh(categories,values)#horizontal bar chart
plt.title("Daily Consumption of Food")
plt.xlabel("Food Categories")
plt.ylabel("Quantity Consumed")
plt.show()
