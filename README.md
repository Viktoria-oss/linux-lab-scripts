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

## Автоматична збірка (GitHub Actions)

Workflow `.github/workflows/build-packages.yml` при кожному пуші в `main`:

- запускає тести скрипта (`tests/test_count_files.sh`);
- збирає RPM-пакет для Fedora 44 і 45 та DEB-пакет для Ubuntu 22.04 і 24.04;
- зберігає пакети як артефакти запуску.

При push  тега виду `v*` (наприклад, `v2.0`) створюється GitHub Release
з готовими пакетами:

```bash
git tag v2.0
git push origin v2.0
```

## Автор

Студент групи ПІ-241 
