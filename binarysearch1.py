import time
import numpy as np
import matplotlib.pyplot as plt

def binarysearch(arr,target):
    low,high = 0,len(arr)
    while low < high:
        mid = (low+high) // 2
        if target < arr[mid]:
            high = mid
        elif target > arr[mid]:
                low = mid + 1
        else:
            return mid
    return -1

elements = np.array([i*1000 for i in range(1,40)])
times = []



for i in range(1,40):
    a = np.random.randint(1000,size = i*1000)
    
    start = time.time()
    binarysearch(a,1)
    end = time.time()
    times.append(end - start)
    print("time taken for binary search in",i*1000,"elements in",end - start,"s")
plt.xlabel('list elements')
plt.ylabel('time complexity')
plt.plot(elements,times,label = "BINARY SEARCH",color = 'red')
plt.grid()
plt.legend()
plt.show()
