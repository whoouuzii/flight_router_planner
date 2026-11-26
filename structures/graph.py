from structures.queue import Queue
from structures.stack import Stack


class FlightGraph:
    def __init__(self):
        # Adjacency list
        self.adjacency_list = {}

    def add_vertex(self, airport_code):
        if airport_code not in self.adjacency_list:
            self.adjacency_list[airport_code] = []

    def add_flight(self, origin, destination):
        if origin not in self.adjacency_list or destination not in self.adjacency_list:
            return False
        if destination not in self.adjacency_list[origin]:
            self.adjacency_list[origin].append(destination)
        return True

    def get_neighbors(self, airport_code):
        return self.adjacency_list.get(airport_code, [])

    def bfs_route(self, origin, destination):
        # Mencari rute dengan jumlah transit paling sedikit (BFS).
        if origin == destination:
            return [origin]

        visited = set()
        queue = Queue()

        visited.add(origin)
        queue.enqueue([origin])  # Menyimpan jalur yang sedang ditempuh

        while not queue.is_empty():
            current_path = queue.dequeue()
            current_airport = current_path[-1]

            for neighbor in self.get_neighbors(current_airport):
                if neighbor == destination:
                    return current_path + [neighbor]
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.enqueue(current_path + [neighbor])

        return None

    def dfs_routes(self, origin, destination):
        # Mencari alternatif rute menggunakan Stack (DFS iteratif).
        if origin == destination:
            return [[origin]]

        found_routes = []
        stack = Stack()
        # Simpan tuple: (bandara_saat_ini, jalur_sejauh_ini, set_visited_jalur_ini)
        stack.push((origin, [origin], {origin}))

        while not stack.is_empty():
            current_airport, path, visited = stack.pop()

            for neighbor in self.get_neighbors(current_airport):
                if neighbor == destination:
                    found_routes.append(path + [neighbor])
                elif neighbor not in visited:
                    new_visited = set(visited)
                    new_visited.add(neighbor)
                    stack.push((neighbor, path + [neighbor], new_visited))

        return found_routes