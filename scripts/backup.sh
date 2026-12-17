#!/bin/bash

FOLDER_ASLI="/home/ubuntu/apps/health-check-api"

FOLDER_BACKUP="/home/ubuntu/backup"

mkdir -p "$FOLDER_BACKUP"

TANGGAL=$(date +"%Y-%m-%d_%H-%M-%S")

NAMA_FILE="backup-$TANGGAL.tar.gz"

echo "sedang mem-backup $FOLDER_ASLI...."
tar -czvf "$FOLDER_BACKUP/$NAMA_FILE" "$FOLDER_ASLI"

echo "backup selesai, file tersimpan di: $FOLDER_BACKUP/$NAMA_FILE"
