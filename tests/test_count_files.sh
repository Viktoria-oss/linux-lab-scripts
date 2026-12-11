#!/bin/bash
set -u

SCRIPT="bash ./count_files.sh"
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT

mkdir -p "$TMP/sub"
touch "$TMP/a.txt" "$TMP/b.txt" "$TMP/c.log" "$TMP/sub/d.txt"
ln -s "$TMP/a.txt" "$TMP/link"

fail=0
check() {
    local name="$1" expected="$2" actual="$3"
    if grep -qF -- "$expected" <<< "$actual"; then
        echo "PASS: $name"
    else
        echo "FAIL: $name (очікувалось: '$expected')"
        echo "$actual"
        fail=1
    fi
}

check "regular files"    "Звичайні файли: 3"            "$($SCRIPT "$TMP")"
check "directories"      "Директорії: 1"                "$($SCRIPT "$TMP")"
check "symlinks"         "Символічні посилання: 1"      "$($SCRIPT "$TMP")"
check "extension filter" "Файли з розширенням .txt: 2"  "$($SCRIPT "$TMP" txt)"
check "recursive"        "Файли з розширенням .txt: 3"  "$($SCRIPT "$TMP" txt r)"
check "version"          "count_files"                  "$($SCRIPT --version)"
check "help"             "Використання"                 "$($SCRIPT --help)"

exit $fail
