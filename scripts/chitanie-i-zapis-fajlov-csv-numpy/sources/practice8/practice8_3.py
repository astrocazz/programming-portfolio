import numpy as np
import os
import matplotlib.pyplot as plt
datalist_raw = os.listdir('CCD2008')
datalist = []
average = []
temperat = []
for i in range(len(datalist_raw)):
    if '.dat' in datalist_raw[i]:
        datalist.append(datalist_raw[i])

for i in range(len(datalist)):
    fullfilename = 'CCD2008' + datalist[i]
    filename = datalist[i]
    temp = int(filename[0:3])
    data = np.fromfile(fullfilename, dtype = np.uint16)
    average.append(np.mean(data))
    temperat.append(temp)
plt.plot(average, temperat)    
plt.show()