import time
import numpy as np
import matplotlib.pyplot as plt

def linearsearch(A,x):
    for i in range(0,len(A)):
        if A[i] == x:
            print("search is success at posistion",i)
            return
    print("search is not success")

elements = np.array([i*1000 for i in range(1,40)])
times = list()

for i in range(1,40):
   
    a = np.random.randint(1000,size = i*1000)
    start = time.time()
    linearsearch(a,1)
    end = time.time()
    times.append(end - start)
    print("time taken linearsearch in",i*1000,"elements is",end - start,"s")

plt.xlabel('list length')
plt.ylabel('time complexiity')
plt.plot(elements,times,label = "linearsearch",color = 'red',marker = 'o')
plt.grid()
plt.legend()
plt.show()
                 
