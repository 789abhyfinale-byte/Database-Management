import time
import numpy as np
import matplotlib.pyplot as plt


def quicksort(arr):
    if len (arr) <= 1:
        return arr
    else:
        pivot = arr[len(arr)//2]
        left = [x for x in arr if x > pivot]
        middle = [x for x in arr if x == pivot]
        right = [x for x in arr if x < pivot]
        return quicksort(left)+middle+quicksort(right)
    sizes = [1000*i for i in range (1,10)]
    times = []
    for size in sizes:
        arr = np.random.randint(0,1000,sizes)
        start = time.time()
        sorted_array = quicksort(arr)
        end = time.time()

    times.append(end - start)
    print(f"quicksort sorted {size}elements in {end - start:.6f}seconds")
    plt.xlabel('list length')
    plt.ylabel('time complexity')
    plt.plot(sizes,times,marker = '0',label = "quicksort")
    plt.legend()
    plt.grid()
    plt.show()
