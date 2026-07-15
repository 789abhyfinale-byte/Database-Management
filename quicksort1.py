import time
import numpy as np
import matplotlib.pyplot as plt

def quicksort(arr):
    if len(arr) <= 1:
        return arr
    else:
        pivot = arr[len(arr)//2]
        left = [x for x in arr if x < pivot]
        middle = [x for x in arr if x == pivot]
        right = [x for x in arr if x > pivot]
        return quicksort(left) + middle + quicksort(right)

sizes = [i*1000 for i in range(1, 10)]
times = []

for size in sizes:
    a = np.random.randint(0,1000,size) 

    start = time.time()
    quicksort(a)
    end = time.time()

    times.append(end - start)

    print("Quicksort sorted",size,"elements in",end - start,"s" )

plt.xlabel('List Length')
plt.ylabel('Time Complexity')
plt.plot(sizes, times, marker='o', label="Quick Sort")
plt.legend()
plt.grid()
plt.show()
