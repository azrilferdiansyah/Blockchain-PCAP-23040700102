# Akuisisi Bukti Jaringan (PCAP), Hashing SHA-256, dan Simulasi Blockchain Menggunakan Python

## Identitas Mahasiswa

**Nama:** Azril Ferdiansyah Romadoni

**NIM:** 23040700102

---

## Deskripsi Tugas

Praktikum ini bertujuan untuk melakukan akuisisi bukti jaringan menggunakan Wireshark, menghitung nilai hash SHA-256 dari file PCAP, serta membangun simulasi blockchain sederhana menggunakan Python untuk menjaga integritas metadata bukti digital.

---

## Tools yang Digunakan

- Wireshark
- Python 3.13
- Scapy
- Visual Studio Code
- GitHub

---

## Struktur Repository

```text
BLOCKCHAIN-PCAP
│
├── README.md
│
├── evidence
│   ├── capture_master.pcapng
│   ├── PCAP01_23040700102.pcap
│   ├── PCAP02_23040700102.pcap
│   ├── PCAP03_23040700102.pcap
│   ├── PCAP04_23040700102.pcap
│   └── PCAP05_23040700102.pcap
│
├── sourcecode
│   └── blockchain_pcap.py
│
├── screenshot
│   ├── hashing_result.png
│   ├── blockchain_result.png
│   └── validation_result.png
│
└── report
    └── Laporan.pdf
```

---

## Akuisisi Data Jaringan

Akuisisi data dilakukan menggunakan aplikasi Wireshark dengan melakukan perekaman lalu lintas jaringan. Hasil capture disimpan dalam format PCAP dan dibagi menjadi lima file dengan jumlah paket berbeda sesuai ketentuan tugas.

| File | Jumlah Paket |
|--------|--------|
| PCAP01_23040700102.pcap | 30 Paket |
| PCAP02_23040700102.pcap | 50 Paket |
| PCAP03_23040700102.pcap | 70 Paket |
| PCAP04_23040700102.pcap | 90 Paket |
| PCAP05_23040700102.pcap | 100 Paket |

---

## Perhitungan Hash SHA-256

Program Python menghitung nilai SHA-256 untuk setiap file PCAP sebagai identitas digital yang digunakan untuk menjaga integritas bukti digital.

Informasi yang ditampilkan:

- Nama File
- Jumlah Paket
- Ukuran File
- Nilai SHA-256

---

## Simulasi Blockchain

Blockchain sederhana dibuat menggunakan Python dengan komponen:

- Index
- Timestamp
- Evidence File
- Packet Count
- Evidence Hash (SHA-256)
- Previous Hash
- Block Hash

Struktur blockchain terdiri dari:

- 1 Genesis Block
- 5 Evidence Block

Setiap file PCAP direpresentasikan sebagai satu block dan saling terhubung menggunakan Previous Hash.

---

## Validasi Blockchain

Validasi blockchain dilakukan dengan memeriksa:

- Kesesuaian Previous Hash
- Kesesuaian Block Hash
- Integritas keseluruhan blockchain

Contoh hasil validasi:

```text
Blockchain Validation : VALID
```

---

## Screenshot Hasil

### Hasil Hashing SHA-256

![Hashing Result](screenshot/hashing_result.png)

### Hasil Simulasi Blockchain

![Blockchain Result](screenshot/blockchain_result.png)

### Hasil Validasi Blockchain

![Validation Result](screenshot/validation_result.png)

---

## Cara Menjalankan Program

Masuk ke folder sourcecode:

```bash
cd sourcecode
```

Jalankan program:

```bash
python blockchain_pcap.py
```

Program akan:

1. Membaca seluruh file PCAP pada folder evidence.
2. Menghitung hash SHA-256.
3. Membuat blockchain sederhana.
4. Menampilkan hasil blockchain.
5. Melakukan validasi blockchain.

---

## Hasil Validasi

Berdasarkan hasil pengujian, blockchain berhasil divalidasi dengan status:

```text
Blockchain Validation : VALID
```

Status tersebut menunjukkan bahwa seluruh block terhubung dengan benar dan tidak terdapat perubahan data pada blockchain.

---

## Kesimpulan

Akuisisi bukti jaringan menggunakan Wireshark, perhitungan hash SHA-256, serta simulasi blockchain sederhana menggunakan Python berhasil diimplementasikan. Setiap file PCAP direpresentasikan sebagai block yang saling terhubung melalui mekanisme hash sehingga integritas metadata bukti digital dapat dipertahankan dan diverifikasi melalui proses validasi blockchain.