Flight Route Planner (Python CLI)

Aplikasi simulasi perencanaan rute penerbangan antarbandara berbasis Command Line Interface (CLI) menggunakan Python. Proyek ini dikembangkan untuk memenuhi tugas Mini Project Praktikum Struktur Data dengan menerapkan implementasi mandiri struktur data dan algoritma penelusuran graph.

Deskripsi Kasus

Program membantu pengguna mencari rute penerbangan antarbandara berdasarkan jaringan penerbangan sederhana. Setiap bandara dimodelkan sebagai titik (vertex) dan setiap penerbangan langsung sebagai hubungan berarah (directed edge). Program dapat menampilkan rute dengan jumlah transit paling sedikit menggunakan algoritma BFS (Breadth-First Search) pada graph tak berbobot, serta menampilkan berbagai alternatif rute menggunakan algoritma DFS (Depth-First Search).

Struktur Folder Proyek

flight_route_planner/
├── main.py                  # Program utama CLI, tampilan menu (0-7), dan kontrol navigasi
├── models/
│   └── airport_model.py     # Manajemen data bandara (Dictionary, Array List, validasi IATA)
├── structures/
│   ├── linked_list.py       # Implementasi Single Linked List untuk riwayat pencarian
│   ├── stack.py             # Implementasi Stack (LIFO) manual untuk algoritma DFS
│   ├── queue.py             # Implementasi Queue (FIFO) manual untuk algoritma BFS
│   └── graph.py             # Implementasi Graph Adjacency List, BFS, dan DFS
├── services/
│   └── flight_service.py    # Integrasi modul, logika pencarian, dan data awal bandara
└── README.md                # Dokumentasi proyek


Struktur Data yang Diterapkan

Dictionary (models/airport_model.py): Menyimpan detail informasi bandara (nama dan kota) dengan kode IATA 3 huruf sebagai key untuk pencarian cepat.

Array List (models/airport_model.py): Menyimpan dan menampilkan seluruh daftar bandara maupun urutan jalur rute penerbangan.

Set (structures/graph.py): Mencatat bandara yang telah dikunjungi (visited) saat penelusuran BFS dan DFS agar tidak terjadi kunjungan berulang (infinite loop).

Single Linked List (structures/linked_list.py): Menyimpan riwayat pencarian rute pengguna secara berurutan dalam bentuk node dinamis.

Queue (structures/queue.py): Struktur data First-In, First-Out (FIFO) yang dibangun manual menggunakan node untuk mendukung penelusuran lapis demi lapis pada algoritma BFS.

Stack (structures/stack.py): Struktur data Last-In, First-Out (LIFO) yang dibangun manual menggunakan node untuk mendukung penelusuran mendalam pada algoritma DFS.

Graph Adjacency List (structures/graph.py): Memodelkan jaringan bandara beserta daftar penerbangan langsung yang terhubung dari masing-masing bandara.

Cara Menjalankan Program

Pastikan Python 3.8+ sudah terinstal di komputer Anda.

Buka terminal dan arahkan direktori kerja ke dalam folder flight_route_planner:

cd flight_route_planner


Jalankan file utama program:

python main.py


(Catatan: Gunakan python3 main.py jika menggunakan macOS atau Linux).

Daftar Menu Aplikasi

Tampilkan Daftar Bandara & Koneksi — Menampilkan seluruh bandara yang terdaftar (9 bandara awal + bandara tambahan) beserta rute penerbangan langsungnya.

Tambah Bandara Baru — Mendaftarkan bandara baru dengan validasi kode IATA 3 huruf alfabet yang unik.

Ubah Data Bandara — Memperbarui nama bandara dan kota dari kode bandara yang sudah terdaftar.

Tambah Hubungan Penerbangan Langsung — Menambahkan koneksi penerbangan langsung dari bandara asal ke bandara tujuan.

Cari Rute Transit Terpendek (BFS) — Mencari jalur penerbangan dengan jumlah transit paling sedikit menggunakan Breadth-First Search.

Cari Alternatif Rute Penerbangan (DFS) — Menampilkan semua kemungkinan jalur penerbangan alternatif menggunakan Depth-First Search.

Lihat Riwayat Pencarian (Linked List) — Menampilkan log seluruh pencarian rute yang telah dilakukan selama sesi program berjalan.

Keluar — Mengakhiri program.

Contoh Penggunaan

1. Pencarian Rute Transit Terpendek (Menu 5 - BFS)

Input Bandara Asal: JKT

Input Bandara Tujuan: TYO

Output:

[Hasil BFS] Rute Minimum Transit: JKT -> SIN -> TYO
Total Penerbangan: 2 | Jumlah Transit: 1


2. Pencarian Alternatif Rute (Menu 6 - DFS)

Input Bandara Asal: JKT

Input Bandara Tujuan: TYO

Output:

[Hasil DFS] Ditemukan 5 rute dari JKT ke TYO:
  1. JKT -> KUL -> SIN -> TYO (Transit: 2)
  2. JKT -> KUL -> SIN -> BKK -> TYO (Transit: 3)
  3. JKT -> KUL -> BKK -> TYO (Transit: 2)
  ...


3. Penanganan Kondisi Tepi (Edge Cases)

Kode Bandara Tidak Terdaftar: Memasukkan asal XYZ akan menampilkan pesan [Info] Salah satu atau kedua kode bandara tidak terdaftar.

Bandara Asal dan Tujuan Sama: Memasukkan asal JKT dan tujuan JKT menghasilkan rute JKT dengan Total Penerbangan: 0 | Jumlah Transit: 0.