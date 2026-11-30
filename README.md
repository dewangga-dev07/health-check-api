# Health Check API

API sederhana untuk mengecek status kesehatan server dan menghitung jumlah kunjungan. Dibuat menggunakan **Python (Flask)** dan **Redis**, lalu di-deploy menggunakan **Docker** ke VPS.

## 🚀 Fitur
- `/health` : Cek status server (mengembalikan `{"status": "ok"}`)
- `/visit` : Menghitung jumlah kunjungan (menggunakan Redis)
- `/info` : Menampilkan info pembuat
- `/skills` : Menampilkan daftar skill DevOps

## 🛠️ Cara Menjalankan (Lokal)
Pastikan Docker dan Docker Compose sudah terinstall.

`docker compose up -d --build`

Akses di browser: `http://localhost:5000/health`

## 🌐 Live Demo (VPS)
Aplikasi ini sudah di-deploy otomatis menggunakan **GitHub Actions** ke VPS.
Cek langsung: [http://43.173.35.217:5000/health](http://43.173.35.217:5000/health)

## 👨‍💻 Author
**Dewangga Putra Wibawa** - Siswa SMKN 2 Yogyakarta
