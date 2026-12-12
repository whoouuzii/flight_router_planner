def create_history_list():
    # Membuat Single linked List kosong untuk mentimpan riwayat pencarian.
    return {"head": None}

def add_history_record(history_list, algorithm, origin, destination, routes_found):
    # Menambahkan catatan pencarian baru ke ujung Single Linked List.
    if not routes_found:
        result_str = "Rute tidak ditemukan"
    elif algorithm == "BFS":
        transit = max(0, len(routes_found) - 2)
        result_str = f"{' -> '. join(routes_found)} ({transit} transit)"
    else:
        result_str = f"Ditemukan {len(routes_found)} alternate route"

    record_text = f"[{algorithm} {origin} -> {destination} | Hasil: {result_str}]"
    new_node = {"data": record_text, "next": None}

    if history_list["head"] is None:
        history_list["head"] = new_node
    else:
        curr = history_list["head"]
        while curr["next"] is not None:
            curr = curr["next"]
        curr["next"] = new_node
    
def display_history(history_list):
    # Menelusuri dan menampilkan seluruh node pada Single Linked List.
    if history_list["head"] is None:
        print("\n[INFO] Belum ada riwayat pencarian pada sesi ini.")
        return
    
    print("\n--- RIWAYAT PENCARIAN RUTE (SINGLE LINKED LIST) ---")
    curr = history_list ["head"]
    idx = 1
    while curr is not None:
        print(f"{idx}. {curr['data']}")
        curr = curr["next"]
        idx += 1