from graph import graph,dijkstra,get_path

def create_distance_matrix():

    matrix={}

    for node in graph:

        distances,_=dijkstra(graph,node)

        matrix[node]=distances

    return matrix

def nearest_neighbour(start,destinations,matrix):
    current=start
    unvisited=destinations.copy()
    route=[start]
    total_distance=0

    while unvisited:
        nearest=min(
            unvisited,
            key=lambda node:matrix[current][node]
        )
        total_distance+=matrix[current][nearest]
        route.append(nearest)
        unvisited.remove(nearest)
        current=nearest

    total_distance+=matrix[current][start]
    route.append(start)

    return route,total_distance

def expand_route(route):
    expanded_route=[route[0]]

    for i in range(len(route)-1):
        _,previous=dijkstra(graph,route[i])
        path=get_path(previous,route[i],route[i+1])
        expanded_route.extend(path[1:])

    return expanded_route

matrix=create_distance_matrix()

print("\nDIJKSTRA SHORTEST PATHS")

for location in ["A","B","C","D"]:

    distances,previous=dijkstra(graph,"W")

    path=get_path(previous,"W",location)

    print("Warehouse to",location)
    print("Path:", " -> ".join(path))
    print("Distance:",distances[location],"km")

destinations=["B","D"]

route,distance=nearest_neighbour(
    "W",
    destinations,
    matrix
)

route,distance=nearest_neighbour("W",destinations,matrix)

actual_route=expand_route(route)

print("\nNEAREST NEIGHBOUR DELIVERY ROUTE")
print("Delivery Stops:", " -> ".join(route))
print("Actual Road Route:", " -> ".join(actual_route))
print("Total Delivery Distance:",distance,"km")