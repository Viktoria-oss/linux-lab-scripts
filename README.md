# Linux Lab Scripts

Колекція Bash-скриптів для лабораторних робіт
з курсу "Системне програмування та адміністрування ОС".

## Вміст

- `count_files.sh` - скрипт для підрахунку файлів, директорій і символічних посилань
- `tests/` - тести скрипта
- `packaging/rpm/` - файли для збірки RPM-пакета (spec, man-сторінка, конфігурація)
- `packaging/deb/` - файли для збірки DEB-пакета
- `docs/` - документація (порівняння RPM і DEB, налаштування Jenkins)
- `.github/workflows/` - workflow GitHub Actions
- `Jenkinsfile` - опис Jenkins Pipeline
- `docker-compose.yml`, `jenkins/` - Docker-середовище Jenkins (master і агенти)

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

При push тега виду `v*` (наприклад, `v2.0`) створюється GitHub Release
з готовими пакетами:

```bash
git tag v2.0
git push origin v2.0
```

## Jenkins CI/CD Pipeline

Для автоматизації збирання та публікації пакетів налаштовано Jenkins Pipeline.

Налаштування середовища, завдання та відхилення від методички описані в [docs/jenkins-setup.md](docs/jenkins-setup.md).

Pipeline виконує такі етапи:

- перевіряє синтаксис Bash-скрипта та запускає його;
- виконує статичний аналіз коду за допомогою ShellCheck;
- паралельно збирає RPM- та DEB-пакети в середовищах Fedora та Ubuntu;
- перевіряє встановлення, запуск і видалення зібраних пакетів;
- публікує пакети в локальному сховищі з автоматичним формуванням метаданих DEB і RPM;
- створює та відправляє Git-теги на GitHub.

Зібрані пакети зберігаються в локальному сховищі на основі Docker volume, тому не видаляються після очищення робочої директорії Jenkins.

## Версіонування пакетів

Номер збірки Jenkins автоматично додається до версії пакетів:

- DEB: базова версія береться з `packaging/deb/debian/changelog`, наприклад `1.0-2+build19`;
- RPM: номер збірки використовується як `Release`, наприклад `2.0-19.fc45`.

Для кожної збірки створюється анотований Git-тег формату `jenkins-<версія>-build<номер>`, наприклад `jenkins-2.0-build19`.

## Сповіщення

Після завершення Pipeline Jenkins надсилає електронне повідомлення з результатом збірки.

## Автор

Студент групи ПІ-241 Подтергера Вікторія
