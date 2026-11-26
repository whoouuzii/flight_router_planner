class HistoryNode:
    def __init__(self, origin, destination, method, route_result):
        self.origin = origin
        self.destination = destination
        self.method = method
        self.route_result = route_result
        self.next = None


class SearchHistory:
    def __init__(self):
        self.head = None

    def append(self, origin, destination, method, route_result):
        new_node = HistoryNode(origin, destination, method, route_result)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def display(self):
        if not self.head:
            print("\n[Info] Belum ada riwayat pencarian rute.")
            return
        print("\n=== RIWAYAT PENCARIAN RUTE ===")
        current = self.head
        nomor = 1
        while current:
            rute_str = " -> ".join(current.route_result) if current.route_result else "Tidak ditemukan"
            print(f"{nomor}. [{current.method}] {current.origin} ke {current.destination} | Hasil: {rute_str}")
            current = current.next
            nomor += 1