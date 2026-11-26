from models.airport_model import AirportRegistry
from structures.graph import FlightGraph
from structures.linked_list import SearchHistory


class FlightPlannerService:
    def __init__(self):
        self.registry = AirportRegistry()
        self.graph = FlightGraph()
        self.history = SearchHistory()
        self._seed_initial_data()

    def _seed_initial_data(self):
        # Mengisi 9 data bandara dan rute contoh.
        initial_airports = [
            ("CGK", "Soekarno-Hatta International", "Jakarta"),
            ("SUB", "Juanda International", "Surabaya"),
            ("DPS", "Ngurah Rai International", "Denpasar"),
            ("UPG", "Sultan Hasanuddin", "Makassar"),
            ("KNO", "Kualanamu International", "Medan"),
            ("SIN", "Changi International", "Singapura"),
            ("KUL", "Kuala Lumpur International", "Kuala Lumpur"),
            ("BKK", "Suvarnabhumi Airport", "Bangkok"),
            ("HND", "Haneda International", "Tokyo"),
        ]
        for code, name, city in initial_airports:
            self.register_airport(code, name, city)

        initial_flights = [
            ("CGK", "SUB"), ("CGK", "DPS"), ("CGK", "KNO"),
            ("CGK", "SIN"), ("CGK", "KUL"),
            ("SUB", "DPS"), ("SUB", "UPG"),
            ("DPS", "UPG"), ("DPS", "SIN"),
            ("KNO", "KUL"), ("KUL", "BKK"), ("KUL", "SIN"),
            ("SIN", "BKK"), ("SIN", "HND"), ("BKK", "HND")
        ]
        for origin, dest in initial_flights:
            self.add_direct_flight(origin, dest)

    def register_airport(self, code, name, city):
        success, msg = self.registry.add_airport(code, name, city)
        if success:
            self.graph.add_vertex(code.upper().strip())
        return success, msg

    def add_direct_flight(self, origin, destination):
        origin = origin.upper().strip()
        destination = destination.upper().strip()

        if not self.registry.search_airport(origin):
            return False, f"Bandara asal '{origin}' tidak terdaftar."
        if not self.registry.search_airport(destination):
            return False, f"Bandara tujuan '{destination}' tidak terdaftar."
        if origin == destination:
            return False, "Bandara asal dan tujuan tidak boleh sama."

        added = self.graph.add_flight(origin, destination)
        if added:
            return True, f"Rute langsung {origin} -> {destination} berhasil ditambahkan."
        return False, "Gagal menambahkan rute."

    def find_minimum_transit_route(self, origin, destination):
        origin = origin.upper().strip()
        destination = destination.upper().strip()

        if not self.registry.search_airport(origin) or not self.registry.search_airport(destination):
            return None, "Salah satu atau kedua kode bandara tidak terdaftar."

        route = self.graph.bfs_route(origin, destination)
        self.history.append(origin, destination, "BFS (Min Transit)", route)
        if not route:
            return None, f"Tidak ada jalur penerbangan dari {origin} ke {destination}."
        return route, "Rute ditemukan."

    def find_alternative_routes(self, origin, destination):
        origin = origin.upper().strip()
        destination = destination.upper().strip()

        if not self.registry.search_airport(origin) or not self.registry.search_airport(destination):
            return None, "Salah satu atau kedua kode bandara tidak terdaftar."

        routes = self.graph.dfs_routes(origin, destination)
        first_route = routes[0] if routes else None
        self.history.append(origin, destination, "DFS (Alternatif)", first_route)
        if not routes:
            return None, f"Tidak ada jalur penerbangan dari {origin} ke {destination}."
        return routes, "Alternatif rute ditemukan."