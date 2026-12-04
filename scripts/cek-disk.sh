#!/bin/bash

PEMAKAIAN=$(df -h | awk '$6 == "/" {print $5}' | tr -d '%')

BATAS=80

echo "=== Cek Pemakaian Disk ==="
echo "Pemakaian Disk Anda saat ini: $PEMAKAIAN%"

if [ "$PEMAKAIAN" -ge "$BATAS" ];then
	echo "Warning: Disk Anda Hampir Penuh!! Segera Bersihkan."
else
	echo "Aman: Disk Masih Cukup Lega."
fi
