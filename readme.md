<div align="center">

# Flight Route Planner (Python CLI)

Simulasi Pencarian Rute Penerbangan Antarbandara Berbasis Struktur Data & Algoritma Graf

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Interface](https://img.shields.io/badge/Interface-CLI-2EA44F?style=for-the-badge&logo=gnubash&logoColor=white)
![Status](https://img.shields.io/badge/Status-Completed-success?style=for-the-badge)

</div>

---

## Deskripsi Proyek

**Flight Route Planner** adalah aplikasi berbasis *Command Line Interface* (CLI) yang dibangun menggunakan Python untuk mensimulasikan perencanaan dan pencarian rute penerbangan antarbandara. Program ini memodelkan jaringan penerbangan sebagai **Unweighted Directed Graph** dan mengimplementasikan struktur data secara mandiri tanpa bergantung pada *library* struktur data siap pakai.

### Fitur Utama
- **Manajemen Data Bandara:** Menampilkan daftar bandara beserta koneksi langsungnya, menambah bandara baru dengan validasi kode IATA 3 huruf, serta memperbarui informasi bandara.
- **Manajemen Rute Penerbangan:** Menambahkan hubungan penerbangan langsung berarah (*directed edge*) maupun rangkaian rute berantai (*multi-transit*) sekaligus.
- **Pencarian Rute Minimum Transit (BFS):** Menemukan jalur penerbangan dengan jumlah transit paling sedikit menggunakan *Breadth-First Search* dan struktur *Queue*.
- **Pencarian Alternatif Rute (DFS):** Menampilkan berbagai variasi jalur yang mungkin ditempuh menggunakan *Depth-First Search* dan struktur *Stack*.
- **Riwayat Pencarian Otomatis:** Mencatat seluruh aktivitas pencarian rute ke dalam *Single Linked List*.

---

## Arsitektur Struktur Data

Seluruh struktur data inti diimplementasikan secara manual menggunakan pendekatan *Object-Oriented Programming* (OOP):

| Struktur Data | Modul / File | Penerapan & Fungsi Utama |
| :--- | :--- | :--- |
| **Graph (Adjacency List)** | `structures/graph.py` | Memodelkan bandara sebagai *vertex* dan rute penerbangan langsung sebagai *directed edge*. |
| **Queue (Manual / FIFO)** | `structures/queue.py` | Mengantrekan jalur penelusuran per lapisan transit pada algoritma **BFS**. |
| **Stack (Manual / LIFO)** | `structures/stack.py` | Menyimpan tumpukan cabang eksplorasi pada algoritma **DFS** iteratif. |
| **Single Linked List** | `structures/linked_list.py` | Menyimpan log riwayat pencarian rute secara dinamis melalui pointer `next`. |
| **Dictionary & Array List** | `models/airport_model.py` | Pencarian profil bandara berbasis *key* kode IATA ($O(1)$) dan penyajian daftar bandara. |
| **Set** | `structures/graph.py` | Mencatat bandara yang telah dikunjungi (`visited`) untuk mencegah pengulangan tanpa batas pada rute melingkar. |

---

## Struktur Direktori

```text
flight_router_planner/
├── main.py                  # Program utama & antarmuka menu CLI interaktif
├── models/
│   └── airport_model.py     # Validasi kode IATA & manajemen data bandara (Dictionary & List)
├── services/
│   └── flight_service.py    # Integrasi modul, logika bisnis & dataset 9 bandara awal
├── structures/
│   ├── graph.py             # Implementasi Graph Adjacency List, BFS, dan DFS
│   ├── linked_list.py       # Implementasi Single Linked List (SearchHistory)
│   ├── queue.py             # Implementasi Queue manual berbasis Node
│   └── stack.py             # Implementasi Stack manual berbasis Node
├── .gitignore               # Mengabaikan file cache Python (__pycache__)
└── README.md                # Dokumentasi proyek
```

---

## Prasyarat & Instalasi

### Dependensi & Lingkungan
- **Runtime:** Python 3.8 atau lebih baru (diuji pada Python 3.11 / 3.13).
- **Sistem Operasi:** Windows, Linux, atau macOS.
- **Dependensi Eksternal:** Tidak ada (`0 third-party packages`), hanya menggunakan *Python Standard Library* (`os`).
- **Alat Tambahan:** Git (opsional, untuk mengunduh repositori via terminal).

### Langkah Instalasi
1. **Clone repositori** ke perangkat lokal:
   ```bash
   git clone [https://github.com/whoouuzii/flight_router_planner.git](https://github.com/whoouuzii/flight_router_planner.git)
   cd flight_router_planner
   ```
   *(Alternatif tanpa Git: klik tombol **Code** pada halaman repositori ini, pilih **Download ZIP**, ekstrak berkasnya, lalu buka folder hasil ekstraksi di terminal).*

2. **Pastikan Python terpasang** dan jalankan program utama:
   ```bash
   python main.py
   ```

---

## Konfigurasi & Cara Penggunaan

### Konfigurasi Awal
- **Tanpa File `.env`:** Tidak membutuhkan pengaturan variabel lingkungan maupun database eksternal.
- **Dataset Bawaan:** Saat program dijalankan, layar terminal dibersihkan satu kali dan sistem otomatis memuat **9 bandara awal** (`CGK`, `SUB`, `DPS`, `UPG`, `KNO`, `SIN`, `KUL`, `BKK`, `HND`) beserta koneksi penerbangan dasarnya di memori.

### Alur Kerja Menu CLI
```text
==============================================
      FLIGHT ROUTE PLANNER (PYTHON CLI)
==============================================
1. Tampilkan Daftar Bandara & Koneksi
2. Tambah Bandara Baru
3. Ubah Data Bandara
4. Tambah Hubungan Penerbangan Langsung
5. Cari Rute Transit Terpendek (BFS)
6. Cari Alternatif Rute Penerbangan (DFS)
7. Lihat Riwayat Pencarian (Linked List)
0. Keluar
==============================================
Pilih menu (0-7):
```

- **Menu `1`:** Menampilkan seluruh bandara beserta daftar penerbangan langsungnya.
- **Menu `2`:** Menambahkan bandara baru dengan kode IATA **3 huruf unik** (contoh: `LAX`), nama bandara, dan kota.
- **Menu `3`:** Memperbarui nama bandara dan kota berdasarkan kode IATA yang terdaftar.
- **Menu `4`:** Menambahkan rute penerbangan baru dengan 2 pilihan format:
  - **1 rute langsung:** ketik `HND, LAX` atau `HND -> LAX`.
  - **Rute berantai (multi-transit):** ketik `CGK -> SIN -> HND -> LAX` (atau pisahkan dengan koma).
- **Menu `5`:** Mencari **1 rute dengan transit paling sedikit** menggunakan algoritma **BFS**.
- **Menu `6`:** Menampilkan **seluruh alternatif rute** beserta jumlah transitnya menggunakan algoritma **DFS**.
- **Menu `7`:** Menampilkan riwayat pencarian rute selama sesi aktif.
- **Menu `0`:** Keluar dari program *(data tambahan selama sesi berlangsung bersifat sementara di memori)*.

### Contoh Demo di Terminal
```text
--- TAMBAH HUBUNGAN PENERBANGAN ---
Format 1 rute   : CGK, SIN
Format transit  : (pisahkan dengan -> atau koma)
Masukkan Rute Penerbangan: CGK -> SIN -> HND -> LAX

[Berhasil] Rangkaian rute berantai berhasil ditambahkan!
  Jalur Utama   : CGK -> SIN -> HND -> LAX
  Jumlah Transit: 2 transit (via SIN, HND)
  Detail Segmen (Edge Graph):
    1. CGK -> SIN
    2. SIN -> HND
    3. HND -> LAX

Tekan [Enter] untuk kembali ke menu utama...
```
