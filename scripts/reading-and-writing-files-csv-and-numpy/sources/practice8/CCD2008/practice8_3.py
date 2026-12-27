import numpy as np 
import matplotlib.pyplot as plt
t = [-30, -60, -65, -70, -75]
noise = [np.float64(186.662109375), np.float64(163.9462890625), np.float64(153.505859375), np.float64(149.935546875), np.float64(148.5107421875)]
plt.plot(noise, t, 'ro')
plt.show()