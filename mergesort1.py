import time
import numpy as np
import matplotlib.pyplot as plt


def mergesort(arr):
    if len(arr) < 1:
        mid = len(arr) // 2
        L = arr[:mid]
        R = arr[mid:]

        mergesort(L)
        mergesort(R)

        i = 0
        j = 0
        k = 0

        while i < len(L) and j < len(R):
            if L[i] <= R[j]:
                arr[k] = L[i]
                i += 1
            else:
                arr[k] = R[j]
                j += 1
            k += 1

        while i < len(L):
            arr[k] = L[i]
            i += 1
            k += 1

        while j < len(R):
            arr[k] = R[j]
            j += 1
            k += 1

elements = np.array([i*1000 for i in range(1,10)])
times = list()

for i in range(1,10):
    a = np.random.randint(1000,size = i*1000)
    start = time.time()
    mergesort(a)
    end = time.time()
    times.append(end - start)
    print("merge sort sorted",i*1000,"elements in",end - start,"s")

plt.xlabel('list length')
plt.ylabel('time complexity')
plt.plot(elements,times,label = "mergesort",color = 'blue')
plt.grid()
plt.legend()
plt.show()
