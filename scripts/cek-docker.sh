#!/bin/bash

echo "=== Cek Status Docker ==="

if systemctl is-active --quiet docker; then
	echo "Docker Anda Sedang Menyala"
else
	echo "Docker Anda Mati. Menyalakan ulang....."
	sudo systemctl start docker
	echo "Docker Anda Sudah Dinyalakan"
fi

echo ""
echo "=== Daftar Container Yang Jalan ==="
docker ps --format "table {{.Names}}\t{{.Status}}"
