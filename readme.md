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
* **Manajemen Data Bandara:** Menampilkan daftar bandara beserta koneksi langsungnya, menambah bandara baru dengan validasi kode IATA 3 huruf, serta memperbarui informasi bandara.
* **Manajemen Rute Penerbangan:** Menambahkan hubungan penerbangan langsung berarah (*directed edge*) antarbandara.
* **Pencarian Rute Minimum Transit (BFS):** Menemukan jalur penerbangan dengan jumlah transit paling sedikit menggunakan *Breadth-First Search* dan struktur *Queue*.
* **Pencarian Alternatif Rute (DFS):** Menampilkan berbagai variasi jalur yang mungkin ditempuh menggunakan *Depth-First Search* dan struktur *Stack*.
* **Riwayat Pencarian Otomatis:** Mencatat seluruh aktivitas pencarian rute ke dalam *Single Linked List*.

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