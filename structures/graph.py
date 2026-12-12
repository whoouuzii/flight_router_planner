from structures.queue import create_queue, enqueue, dequeue, is_queue_empty
from structures.stack import create_stack, push, pop, is_stack_empty

def create_graph():
    # Membuat representasi Directed Graph berbasis Adjacency list (Dictionary).
    return{}

def add_vertex(graph, airport_code):
    # Menambahkan simpul (vertex) bandara ke dalam graf jika beblum ada.
    if airport_code not  in graph:
        graph[airport_code] = []
    
def add_directed_edge(graph, origin, destination):
    # Menambahkan alur penerbangan berarah (origin -> destination).
    if origin not in graph or destination not in graph:
        return False, "Bandara asal atau tujuan belum terdaftar di graf."
    if origin == destination:
        return False, "Bandara asal dan tujuan tidak boleh sama."
    if destination in graph[origin]:
        return False, f"Rute langsung {origin} -> {destination} sudah ada."

    graph[origin].append(destination)
    return True, f"Rute langsung{origin} -> {destination} berhasil ditambahka"

def get_neighbors(graph, airport_code):
    # Mengembalikan daftar bandara tujuan langsung dari suatu bandara.
    return graph.get(airport_code, [])

def bfs_shortest_transit(graph, start, goal):
    # Mencari rute dengan jumlah transit paling sedikit
    # Menggunakan Breadth-First Search (BFS) dan struktur data Queue.
    if start not in graph or goal not in graph:
        return None
    if start == goal:
        return [start]

    queue = create_queue()
    visited = set()

    enqueue(queue, [start])
    visited.add(start)

    while not is_queue_empty(queue):
        current_path = dequeue(queue)
        current_airport = current_path[-1]

        if current_airport == goal:
            return current_path
        
        for neighbor in get_neighbors(graph, current_airport):
            if neighbor not in visited:
                visited.add(neighbor)
                enqueue(queue, current_path + [neighbor])

    return None

def dfs_all_routes(graph, start, goal):
    # Mencari seluruh alternatif rute penerbangan
    # Menggunakan Depth-First Search (DFS) iteratif dan struktur data Stack.
    if start not in graph or goal not in graph:
        return []
    if start == goal:
        return [[start]]

    all_routes = []
    stack = create_stack()
    push(stack, (start, [start]))

    while not is_stack_empty(stack):
        current_airport, path = pop(stack)
        
        if current_airport == goal:
            all_routes.append(path)
            continue

        # dibalik (reversed) agar urutan eksplorasi sesuai urutan daftar neighbors
        for neighbor in reversed(get_neighbors(graph, current_airport)):
            if neighbors not in path:
                push(stack, (neighbor, path +[neighbor]))

    return all_routes