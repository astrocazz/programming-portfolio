import numpy as np
import os
import matplotlib.pyplot as plt
datalist_raw = os.listdir('CCD2008')
datalist = []
while 1 > 0:
    k = int(input('Write amount of seconds you want to measure\n'))
    for i in range(len(datalist_raw)):
        if '.dat' in datalist_raw[i]  and f'{k}' in datalist_raw[i]:
            datalist.append(datalist_raw[i])
    for i in range(len(datalist)):
        filename = 'CCD2008/' +  datalist[i]
        print(filename)
        data = np.fromfile(filename, dtype = np.uint16)
        plt.plot(data, label = datalist[i][:3] + 'C' + f' {k} sec', linewidth = 0.4)
    plt.legend()
    plt.show()