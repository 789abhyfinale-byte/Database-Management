import time
import numpy as np
import matplotlib.pyplot as plt

def mergesort(array):
    if len(array) > 1:
        mid = len(array)
        L = array[:mid]
        R = array[mid:]

        mergesort(L)
        mergesort(R)


        i = 0
        j = 0
        k = 0



        while i < len(L) and j < len(R):
            if L[i] <= R[j]:
                array[k] = L[i]
                i += 1

            else:
                array[k] = R[i]
                j += 1
                k += 1

                while i < len (L):
                    array [k] = L[i]
                    i += 1
                    k += 1

                    while j < len(R):
                        array[k] = R[j]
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

print("merge sort sorted",i*1000,"elements in", end - start,"s")

plt.xlabel('list length')
plt.ylabel('time complexity')
plt.plot(elements,times,label = "mergesort")
plt.grid()
plt.legend()
plt.show()
                    
