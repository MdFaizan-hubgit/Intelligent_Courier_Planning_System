import heapq

graph={
    "W":[("A",4),("B",7),("D",9)],
    "A":[("W",4),("B",3),("C",8)],
    "B":[("W",7),("A",3),("C",2),("D",5)],
    "C":[("A",8),("B",2),("D",2)],
    "D":[("W",9),("B",5),("C",2)]
}

def dijkstra(graph,start):

    distances={node:float('inf') for node in graph}
    previous={node:None for node in graph}

    distances[start]=0

    pq=[(0,start)]

    while pq:

        current_distance,current_node=heapq.heappop(pq)

        if current_distance>distances[current_node]:
            continue

        for neighbour,weight in graph[current_node]:

            distance=current_distance+weight

            if distance<distances[neighbour]:

                distances[neighbour]=distance
                previous[neighbour]=current_node

                heapq.heappush(pq,(distance,neighbour))

    return distances,previous

def get_path(previous,start,end):

    path=[]
    current=end

    while current is not None:

        path.append(current)
        current=previous[current]

    path.reverse()

    if path[0]!=start:
        return []

    return path