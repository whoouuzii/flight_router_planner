from models.airport_model import (
    create_airport_registry,
    add_airport,
    search_airport,
)
from structures.graph import (
    create_graph,
    add_vertex,
    add_directed_edge,
    bfs_shortest_transit,
    dfs_all_routes,
)
from structures.linked_list import (
    create_history_list,
    add_history_record,
)


def init_planner_state():
    """Menginisialisasi state aplikasi (registry, graph, history) dan dataset awal."""
    state = {
        "registry": create_airport_registry(),
        "graph": create_graph(),
        "history": create_history_list(),
    }
    seed_initial_data(state)
    return state


def register_airport(state, code, name, city):
    """Mendaftarkan bandara ke registry sekaligus menambahkannya sebagai vertex graf."""
    success, msg = add_airport(state["registry"], code, name, city)
    if success:
        add_vertex(state["graph"], code.strip().upper())
    return success, msg


def add_direct_flight(state, origin, destination):
    """Menambahkan satu hubungan penerbangan langsung berarah."""
    origin = origin.strip().upper()
    destination = destination.strip().upper()

    if not search_airport(state["registry"], origin):
        return False, f"Bandara asal '{origin}' tidak terdaftar."
    if not search_airport(state["registry"], destination):
        return False, f"Bandara tujuan '{destination}' tidak terdaftar."

    return add_directed_edge(state["graph"], origin, destination)


def add_chained_flights(state, route_input):
    """
    Menambahkan 1 rute langsung (CGK -> SIN) atau rangkaian rute berantai
    sekaligus (CGK -> SIN -> HND -> LAX).
    """
    cleaned = route_input.replace("->", ",")
    stops = [code.strip().upper() for code in cleaned.split(",") if code.strip()]

    if len(stops) < 2:
        return ["[Error] Masukkan minimal 2 kode bandara (contoh: CGK -> SIN atau CGK -> SIN -> HND -> LAX)."]

    for code in stops:
        if not search_airport(state["registry"], code):
            return [f"[Error] Kode bandara '{code}' tidak terdaftar. Pastikan semua bandara sudah ditambahkan."]

    for i in range(len(stops) - 1):
        if stops[i] == stops[i + 1]:
            return [f"[Error] Bandara asal dan tujuan pada segmen '{stops[i]} -> {stops[i+1]}' tidak boleh sama."]

    for i in range(len(stops) - 1):
        add_direct_flight(state, stops[i], stops[i + 1])

    if len(stops) == 2:
        return [f"[Berhasil] Rute langsung {stops[0]} -> {stops[1]} berhasil ditambahkan ke jaringan."]

    jalur_lengkap = " -> ".join(stops)
    jumlah_transit = len(stops) - 2
    titik_transit = ", ".join(stops[1:-1])

    output = [
        "[Berhasil] Rangkaian rute berantai berhasil ditambahkan!",
        f"  Jalur Utama   : {jalur_lengkap}",
        f"  Jumlah Transit: {jumlah_transit} transit (via {titik_transit})",
        "  Detail Segmen (Edge Graph):",
    ]
    for i in range(len(stops) - 1):
        output.append(f"    {i + 1}. {stops[i]} -> {stops[i + 1]}")

    return output


def find_minimum_transit_route(state, origin, destination):
    """Menjalankan BFS dan mencatat hasilnya ke Single Linked List."""
    origin = origin.strip().upper()
    destination = destination.strip().upper()

    if not search_airport(state["registry"], origin):
        return None, f"Bandara asal '{origin}' tidak terdaftar."
    if not search_airport(state["registry"], destination):
        return None, f"Bandara tujuan '{destination}' tidak terdaftar."

    route = bfs_shortest_transit(state["graph"], origin, destination)
    add_history_record(state["history"], "BFS", origin, destination, route)

    if not route:
        return None, f"Tidak ditemukan rute penerbangan dari {origin} ke {destination}."
    return route, "Rute minimum transit ditemukan."


def find_alternative_routes(state, origin, destination):
    """Menjalankan DFS dan mencatat hasilnya ke Single Linked List."""
    origin = origin.strip().upper()
    destination = destination.strip().upper()

    if not search_airport(state["registry"], origin):
        return [], f"Bandara asal '{origin}' tidak terdaftar."
    if not search_airport(state["registry"], destination):
        return [], f"Bandara tujuan '{destination}' tidak terdaftar."

    routes = dfs_all_routes(state["graph"], origin, destination)
    add_history_record(state["history"], "DFS", origin, destination, routes)

    if not routes:
        return [], f"Tidak ditemukan alternatif rute dari {origin} ke {destination}."
    return routes, f"Ditemukan {len(routes)} alternatif rute."


def seed_initial_data(state):
    """Mengisi 9 bandara awal dan rute penerbangan dasar ke dalam memori."""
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
        register_airport(state, code, name, city)

    initial_flights = [
        ("CGK", "SUB"), ("CGK", "DPS"), ("CGK", "KNO"),
        ("CGK", "SIN"), ("CGK", "KUL"),
        ("SUB", "DPS"), ("SUB", "UPG"),
        ("DPS", "UPG"), ("DPS", "SIN"),
        ("KNO", "KUL"),
        ("SIN", "KUL"), ("SIN", "BKK"), ("SIN", "HND"),
        ("KUL", "SIN"), ("KUL", "BKK"),
        ("BKK", "HND"),
    ]
    for origin, dest in initial_flights:
        add_direct_flight(state, origin, dest)