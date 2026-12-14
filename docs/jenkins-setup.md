# Налаштування Jenkins (лабораторні роботи 7 і 8)

## Запуск середовища

```bash
cp .env.example .env    # заповнити значення
docker compose up -d
```

Jenkins доступний за адресами `http://localhost:8080` та `https://localhost:8443`.

Контейнери:

- `jenkins-master` - Jenkins 2.580.3 (образ `jenkins/jenkins:lts` з Docker CLI і плагінами);
- `jenkins-agent` - вузол `agent-1` (build-essential, rpm);
- `jenkins-agent-deb` - вузол `agent-2` (build-essential, debhelper, devscripts, shellcheck).

Дані Jenkins зберігаються в `~/jenkins_data` на хості (поза репозиторієм, бо містять паролі).
Резервне копіювання виконує `jenkins/backup.sh` (cron щодня о 02:00, зберігається 7 останніх копій).
Зібрані пакети публікуються в Docker volume `package-repository`
(`deb/` з `Packages.gz`, `rpm/` з `repodata/`).

## Змінні файла `.env` (не комітиться)

Шаблон лежить у `.env.example`:

- `AGENT1_SECRET`, `AGENT2_SECRET` - секрети підключення агентів;
- `JENKINS_SSL_PASS` - пароль сховища ключів для HTTPS;
- `DOCKER_GID` - GID групи `docker` на хості (`getent group docker | cut -d: -f3`).

## Налаштування в інтерфейсі Jenkins (у репозиторії не зберігається)

- Вузли `agent-1` і `agent-2`: Permanent Agent, 2 виконавці, remote root `/home/jenkins/agent`,
  запуск "Launch agent by connecting it to the controller", мітки `rpm build` і `deb shellcheck`.
  У Security - Agents виставлено фіксований TCP-порт 50000.
- Завдання `count-files-pipeline`: Pipeline script from SCM, Git,
  `https://github.com/Viktoria-oss/linux-lab-scripts.git`, гілка `*/main`, Script Path `Jenkinsfile`.
- Облікові дані `github-token` (Username with password): fine-grained токен з правом
  Contents: Read and write, потрібен етапу `Tag Release`.
- Сповіщення: плагін Email Extension, SMTP налаштовано в Manage Jenkins - System, пароль зберігається в Jenkins.

## Відхилення від методичних вказівок і причини

Лабораторна 7:

- Пакета `docker-compose` у цій Ubuntu немає, тому встановлено `docker-compose-v2`
  і використовується команда `docker compose`.
- Параметр `-Djenkins.install.runSetupWizard=false` прибрано: він вимикає майстер початкового
  налаштування, і файл `initialAdminPassword` не створюється, а методичка вимагає цей пароль.
- Агентам у методичці бракує секрету, тому вузли створено вручну, виставлено порт 50000,
  а секрети передаються через `JENKINS_SECRET` у `docker-compose.yml`.
- Для HTTPS використано `--httpsKeyStore` і `--httpsKeyStorePassword`: старі параметри
  `--httpsCertificate` і `--httpsPrivateKey` у цій версії Jenkins не підтримуються.
  HTTP на 8080 залишено, бо агенти підключаються саме через нього.

Лабораторна 8:

- Jenkinsfile адаптовано під версію 2.0: RPM збирається з `count_files.sh`, `count_files.1`
  і `count_files.conf`; DEB збирається з каталогу `count-files-1.0` (версія в `changelog` 1.0-2),
  конфіг для нього береться з `packaging/rpm/`.
- Агенти `agent-1` і `agent-2` не мають Docker CLI, тому Pipeline виконується на вбудованому
  вузлі (`agent { label 'built-in' }`), а в етапах з `docker` додано `reuseNode true`,
  інакше пакети потрапляли б в інший робочий каталог.
- У секції `post` замість `always` використано `cleanup`: `always` виконується раніше за
  `success` і стирав би пакети до архівації.
- Контейнеру `jenkins-master` додано `group_add` з GID групи `docker`, щоб користувач `jenkins`
  мав доступ до `/var/run/docker.sock`, та явні DNS-сервери (8.8.8.8, 1.1.1.1) через
  періодичні збої розпізнавання `github.com`.
- Jenkinsfile лежить у GitHub до створення завдання, бо "Pipeline script from SCM" бере його звідти.
