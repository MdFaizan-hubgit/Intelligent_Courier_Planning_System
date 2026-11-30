import time
import random
import matplotlib.pyplot as plt

from sorting import merge_sort
from knapsack import knapsack
from graph import dijkstra

def generate_parcels(size):
    parcels=[]
    for i in range(size):
        parcels.append({
            "id":"P"+str(i),
            "weight":random.randint(1,10),
            "priority":random.randint(1,5),
            "deadline":random.randint(1,30),
            "value":random.randint(10,100)
        })
    return parcels

def generate_graph(size):
    graph={}
    for i in range(size):
        graph[str(i)]=[]

    for i in range(size-1):
        weight=random.randint(1,10)
        graph[str(i)].append((str(i+1),weight))
        graph[str(i+1)].append((str(i),weight))

    for i in range(size):
        for j in range(i+2,size):
            if random.random()<0.05:
                weight=random.randint(1,10)
                graph[str(i)].append((str(j),weight))
                graph[str(j)].append((str(i),weight))

    return graph

sizes=[10,50,100,200]
sorting_times=[]
knapsack_times=[]
dijkstra_times=[]

for size in sizes:

    parcels=generate_parcels(size)

    start=time.perf_counter()
    merge_sort(parcels)
    sorting_times.append(time.perf_counter()-start)

    start=time.perf_counter()
    knapsack(parcels,50)
    knapsack_times.append(time.perf_counter()-start)

    test_graph=generate_graph(size)
    start=time.perf_counter()
    dijkstra(test_graph,"0")
    dijkstra_times.append(time.perf_counter()-start)

print("\nPERFORMANCE TESTING RESULTS")
print("Input Size | Sorting | Knapsack | Dijkstra")

for i in range(len(sizes)):
    print(
        sizes[i],"|",
        round(sorting_times[i],6),"|",
        round(knapsack_times[i],6),"|",
        round(dijkstra_times[i],6)
    )

plt.plot(sizes,sorting_times,marker='o',label="Merge Sort")
plt.plot(sizes,knapsack_times,marker='o',label="Knapsack DP")
plt.plot(sizes,dijkstra_times,marker='o',label="Dijkstra")

plt.xlabel("Input Size")
plt.ylabel("Execution Time (seconds)")
plt.title("Algorithm Performance Comparison")
plt.legend()
plt.grid()
plt.savefig("performance_chart.png")
plt.show()