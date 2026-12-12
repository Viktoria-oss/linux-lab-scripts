FROM jenkins/inbound-agent:latest

USER root

# Встановлення інструментів для збірки DEB та перевірки скриптів
RUN apt-get update && apt-get install -y \
    build-essential \
    debhelper \
    devscripts \
    shellcheck \
    && rm -rf /var/lib/apt/lists/*

USER jenkins
