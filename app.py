# Emergency Ambulance Route Optimizer - Sandhiya L
# B.Sc CS - DSA Project - Graph + Dijkstra

graph = {
    'Hospital': {'Mainroad': 2, 'Signal': 10},
    'Mainroad': {'Market': 3},
    'Market': {'Signal': 2},
    'Signal': {'Apartment': 1},
    'Apartment': {'Patient House': 1},
    'Patient House': {}
}

def find_shortest_route(start, end):
    distances = {node: float('inf') for node in graph}
    distances[start] = 0
    previous = {node: None for node in graph}
    visited = []
    current = start

    while current != end:
        visited.append(current)
        for neighbour in graph[current]:
            new_distance = distances[current] + graph[current][neighbour]
            if new_distance < distances[neighbour]:
                distances[neighbour] = new_distance
                previous[neighbour] = current

        nearest = None
        smallest = float('inf')
        for node in distances:
            if node not in visited and distances[node] < smallest:
                smallest = distances[node]
                nearest = node
        current = nearest

    route = []
    cur = end
    while cur is not None:
        route.append(cur)
        cur = previous[cur]
    route.reverse()
    return route, distances[end], distances[end] * 5

if __name__ == "__main__":
    route, dist, time = find_shortest_route('Hospital', 'Patient House')
    print("Best Route:", route)
    print("Shortest Distance:", dist, "km")
    print("Estimated Time:", time, "mins")