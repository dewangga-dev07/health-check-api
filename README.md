# Health Check API

API sederhana untuk mengecek status kesehatan server dan menghitung jumlah kunjungan. Project ini dibuat sebagai portofolio belajar DevOps, mulai dari penulisan kode, *containerization*, hingga *deployment* otomatis.

## 🚀 Live Demo
Aplikasi ini sudah berjalan di VPS dengan **HTTPS** dan **Nginx** sebagai *Reverse Proxy*.
# Health Check API

API sederhana untuk mengecek status kesehatan server dan menghitung jumlah kunjungan. Project ini dibuat sebagai portofolio belajar DevOps, mulai dari penulisan kode, containerization, hingga deployment otomatis.

## 🚀 Live Demo
Aplikasi ini sudah berjalan di VPS dengan **HTTPS** dan **Nginx** sebagai Reverse Proxy.

🔗 **[https://dewangga.biz.id/health](https://dewangga.biz.id/health)**

*(Coba juga endpoint `/visit`, `/info`, dan `/skills`)*

## 🛠️ Tech Stack & Arsitektur
- **Aplikasi:** Python (Flask)
- **Database/Cache:** Redis
- **Containerization:** Docker & Docker Compose
- **Web Server:** Nginx (Reverse Proxy & SSL)
- **CI/CD:** GitHub Actions (otomatis build & deploy ke VPS)
- **Server:** VPS Ubuntu 24.04 LTS
- **Domain & SSL:** dewangga.biz.id (Let's Encrypt)

## ⚙️ Fitur
- `/health` : Cek status server (mengembalikan `{"status": "ok"}`)
- `/visit` : Menghitung jumlah kunjungan (menggunakan Redis)
- `/info` : Menampilkan info pembuat
- `/skills` : Menampilkan daftar skill DevOps

## 📦 Cara Menjalankan (Lokal)
Pastikan Docker dan Docker Compose sudah terinstall.

```bash
docker compose up -d --build
```

## 🔄 CI/CD Pipeline
Setiap kali ada `git push` ke branch `main`, GitHub Actions akan otomatis:
1. Menjalankan testing (CI).
2. Melakukan SSH ke VPS.
3. Melakukan `git pull` dan `docker compose up -d --build` (CD).

## 👨‍💻 Author
**Dewangga Putra Wibawa** - Siswa SMKN 2 Yogyakarta
