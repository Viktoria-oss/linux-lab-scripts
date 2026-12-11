# Linux Lab Scripts

Колекція Bash-скриптів для лабораторних робіт
з курсу "Системне програмування та адміністрування ОС".

## Вміст

- `count_files.sh` - скрипт для підрахунку файлів, директорій і символічних посилань
- `packaging/rpm/` - файли для збірки RPM-пакета (spec, man-сторінка, конфігурація)
- `packaging/deb/` - файли для збірки DEB-пакета

## Використання

```bash
./count_files.sh [ДИРЕКТОРІЯ] [РОЗШИРЕННЯ] [r]
./count_files.sh --help
./count_files.sh --version
```

| Параметр | Опис |
|----------|------|
| `ДИРЕКТОРІЯ` | що сканувати (за замовчуванням `/etc`) |
| `РОЗШИРЕННЯ` | рахувати лише файли з цим розширенням, наприклад `conf` |
| `r` | рекурсивний режим |
| `-h`, `--help` | показати довідку |
| `-v`, `--version` | показати версію |

Приклади:

```bash
./count_files.sh /var/log
./count_files.sh /etc conf r
```

## Конфігурація

Значення за замовчуванням можна змінити у файлі `/etc/count_files.conf`
(`DEFAULT_DIR`, `DEFAULT_EXT`, `DEFAULT_RECURSIVE`). Аргументи командного
рядка мають вищий пріоритет за конфігураційний файл.

## Встановлення з PPA

```bash
sudo add-apt-repository ppa:vikapodtergera/count-files
sudo apt update
sudo apt install count-files
```

## Автор

Студент групи ПІ-241
