#!/bin/bash
# Резервне копіювання даних Jenkins

SRC="$HOME/jenkins_data"
DEST="$HOME/jenkins_backups"
KEEP=7

mkdir -p "$DEST"
STAMP=$(date +%Y%m%d-%H%M%S)
FILE="$DEST/jenkins-backup-$STAMP.tar.gz"

if tar -czf "$FILE" --exclude='workspace' --exclude='caches' -C "$SRC" .; then
    echo "Резервну копію створено: $FILE"
else
    echo "Помилка створення резервної копії" >&2
    rm -f "$FILE"
    exit 1
fi

# Видалення старих копій, залишаємо $KEEP останніх
ls -1t "$DEST"/jenkins-backup-*.tar.gz | tail -n +$((KEEP + 1)) | xargs -r rm -f
