import os
from models.airport_model import get_all_airports, update_airport
from structures.graph import get_neighbors
from structures.linked_list import display_history
from services.flight_service import (
    init_planner_state,
    register_airport,
    add_chained_flights,
    find_minimum_transit_route,
    find_alternative_routes,
)


def clear_screen():
    # Membersihkan layar terminal saat pertama kali program dijalankan.
    os.system("cls" if os.name == "nt" else "clear")


def pause_menu():
    # Menahan tampilan hasil hingga pengguna menekan Enter.
    input("\nTekan [Enter] untuk kembali ke menu utama...")


def main():
    clear_screen()
    state = init_planner_state()

    while True:
        print("\n==============================================")
        print("      FLIGHT ROUTE PLANNER (PYTHON CLI)")
        print("==============================================")
        print("1. Tampilkan Daftar Bandara & Koneksi")
        print("2. Tambah Bandara Baru")
        print("3. Ubah Data Bandara")
        print("4. Tambah Hubungan Penerbangan Langsung")
        print("5. Cari Rute Transit Terpendek (BFS)")
        print("6. Cari Alternatif Rute Penerbangan (DFS)")
        print("7. Lihat Riwayat Pencarian (Linked List)")
        print("0. Keluar")
        print("==============================================")

        pilihan = input("Pilih menu (0-7): ").strip()

        if pilihan == "1":
            airports = get_all_airports(state["registry"])
            if not airports:
                print("\n[Info] Data bandara kosong.")
            else:
                print("\n--- DAFTAR BANDARA & RUTE LANGSUNG ---")
                for ap in airports:
                    neighbors = get_neighbors(state["graph"], ap["code"])
                    tujuan_str = ", ".join(neighbors) if neighbors else "Tidak ada penerbangan langsung"
                    print(f"[{ap['code']}] {ap['name']} ({ap['city']}) -> Terhubung ke: {tujuan_str}")
            pause_menu()

        elif pilihan == "2":
            print("\n--- TAMBAH BANDARA BARU ---")
            code = input("Masukkan Kode Bandara (3 huruf, misal BDO): ").strip()
            name = input("Masukkan Nama Bandara: ").strip()
            city = input("Masukkan Kota: ").strip()
            if not name or not city:
                print("[Error] Nama bandara dan kota tidak boleh kosong.")
            else:
                _, msg = register_airport(state, code, name, city)
                print(f"[Info] {msg}")
            pause_menu()

        elif pilihan == "3":
            print("\n--- UBAH DATA BANDARA ---")
            code = input("Masukkan Kode Bandara yang ingin diubah: ").strip()
            new_name = input("Masukkan Nama Bandara Baru: ").strip()
            new_city = input("Masukkan Kota Baru: ").strip()
            if not new_name or not new_city:
                print("[Error] Nama dan kota baru tidak boleh kosong.")
            else:
                _, msg = update_airport(state["registry"], code, new_name, new_city)
                print(f"[Info] {msg}")
            pause_menu()

        elif pilihan == "4":
            print("\n--- TAMBAH HUBUNGAN PENERBANGAN ---")
            print("Format 1 rute\t: CGK, SIN")
            print("Format transit\t: (pisahkan dengan -> atau koma)")
            route_input = input("Masukkan Rute Penerbangan: ").strip()
            logs = add_chained_flights(state, route_input)
            print()
            for log in logs:
                print(log)
            pause_menu()

        elif pilihan == "5":
            print("\n--- CARI RUTE TRANSIT TERPENDEK (BFS) ---")
            origin = input("Masukkan Kode Bandara Asal: ").strip()
            dest = input("Masukkan Kode Bandara Tujuan: ").strip()
            route, msg = find_minimum_transit_route(state, origin, dest)
            if route:
                transit = max(0, len(route) - 2)
                print(f"\n[Hasil BFS] Rute Minimum Transit: {' -> '.join(route)}")
                print(f"Total Penerbangan: {len(route) - 1} | Jumlah Transit: {transit}")
            else:
                print(f"\n[Info] {msg}")
            pause_menu()

        elif pilihan == "6":
            print("\n--- CARI ALTERNATIF RUTE (DFS) ---")
            origin = input("Masukkan Kode Bandara Asal: ").strip()
            dest = input("Masukkan Kode Bandara Tujuan: ").strip()
            routes, msg = find_alternative_routes(state, origin, dest)
            if routes:
                print(f"\n[Hasil DFS] Ditemukan {len(routes)} rute dari {origin.upper()} ke {dest.upper()}:")
                for idx, r in enumerate(routes, start=1):
                    transit = max(0, len(r) - 2)
                    print(f"  {idx}. {' -> '.join(r)} (Transit: {transit})")
            else:
                print(f"\n[Info] {msg}")
            pause_menu()

        elif pilihan == "7":
            display_history(state["history"])
            pause_menu()

        elif pilihan == "0":
            print("\nTerima kasih telah menggunakan Flight Route Planner.")
            break

        else:
            print("\n[Error] Pilihan tidak valid. Masukkan angka 0 sampai 7.")
            pause_menu()


if __name__ == "__main__":
    main()