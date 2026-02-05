#barchart is used to represent categorical data with rectangular bars with heights or lengths proportional to the values that they represent.
import matplotlib.pyplot as plt
import numpy as np
categories=np.array(["Freshman","Sophomore","Junior","Senior"])
values=np.array([300,250,275,225])
plt.pie(values,labels=categories,autopct="%1.1f%%",colors=["#ff9999","#66b3ff","#99ff99","#ffcc99"],shadow=True,startangle=140,explode=(0,0,0,0.1))
#here autopct is used to display percentage on each slice of pie chart
plt.title("Student Distribution by Year")
plt.show()