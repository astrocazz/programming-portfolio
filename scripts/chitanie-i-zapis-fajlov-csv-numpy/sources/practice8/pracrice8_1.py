import numpy as np
import os
import matplotlib.pyplot as plt
datalist_raw = os.listdir('CCD2008')
datalist = []
for i in range(len(datalist_raw)):
    if '.dat' in datalist_raw[i]:
        datalist.append(datalist_raw[i])
while 1 > 0:
    for i in range(len(datalist)):
        print(i, datalist[i])
        if i == len(datalist) - 1:
            print(i+1, 'Exit')
    number = int(input('Choose a file\n'))
    if number == len(datalist):
        break
    filename = 'CCD2008/' +  datalist[int(number)]
    data = np.fromfile(filename, dtype = np.uint16)
    plt.plot(data, linewidth = 0.4)
    plt.show()