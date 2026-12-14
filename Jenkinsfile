pipeline {
    agent { label 'built-in' }

    environment {
        PACKAGE_NAME = 'count-files'
        PACKAGE_VERSION = '2.0'
        DEB_VERSION = '1.0'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
                sh 'ls -la'
            }
        }

        stage('Test Script') {
            steps {
                sh 'chmod +x count_files.sh'
                sh 'bash -n count_files.sh'
                sh './count_files.sh'
            }
        }

        stage('ShellCheck') {
            agent { label 'shellcheck' }
            steps {
                sh 'shellcheck -e SC1090 count_files.sh tests/test_count_files.sh'
            }
        }

        stage('Build Packages') {
            parallel {
                stage('Build RPM') {
                    agent {
                        docker {
                            image 'fedora:latest'
                            reuseNode true
                            args '-u root'
                        }
                    }
                    steps {
                        sh '''
                            dnf install -y rpm-build rpmdevtools
                            rpmdev-setuptree
                            mkdir -p ~/rpmbuild/SOURCES/${PACKAGE_NAME}-${PACKAGE_VERSION}
                            cp count_files.sh packaging/rpm/count_files.1 packaging/rpm/count_files.conf ~/rpmbuild/SOURCES/${PACKAGE_NAME}-${PACKAGE_VERSION}/
                            cd ~/rpmbuild/SOURCES
                            tar czvf ${PACKAGE_NAME}-${PACKAGE_VERSION}.tar.gz ${PACKAGE_NAME}-${PACKAGE_VERSION}
                            cp ${WORKSPACE}/packaging/rpm/count-files.spec ~/rpmbuild/SPECS/
                            rpmbuild -ba --define "build_number ${BUILD_NUMBER}" ~/rpmbuild/SPECS/count-files.spec
                            cp ~/rpmbuild/RPMS/noarch/*.rpm ${WORKSPACE}/
                        '''
                    }
                }

                stage('Build DEB') {
                    agent {
                        docker {
                            image 'ubuntu:latest'
                            reuseNode true
                            args '-u root'
                        }
                    }
                    steps {
                        sh '''
                            apt-get update
                            apt-get install -y build-essential debhelper devscripts
                            mkdir -p build/${PACKAGE_NAME}-${DEB_VERSION}
                            cp count_files.sh build/${PACKAGE_NAME}-${DEB_VERSION}/
                            cp packaging/rpm/count_files.conf build/${PACKAGE_NAME}-${DEB_VERSION}/
                            cp -r packaging/deb/debian build/${PACKAGE_NAME}-${DEB_VERSION}/
                            chmod +x build/${PACKAGE_NAME}-${DEB_VERSION}/debian/rules
                            cd build/${PACKAGE_NAME}-${DEB_VERSION}
                            BASE_VER=$(dpkg-parsechangelog -S Version)
                            DEBFULLNAME="Viktoriia Podterhera" DEBEMAIL="vikapodtergera@gmail.com" dch --newversion "${BASE_VER}+build${BUILD_NUMBER}" --distribution unstable "Jenkins build ${BUILD_NUMBER}"
                            dpkg-buildpackage -us -uc -b
                            cp ../*.deb ${WORKSPACE}/
                        '''
                    }
                }
            }
        }

        stage('Test RPM Installation') {
            agent {
                docker {
                    image 'oraclelinux:8'
                    reuseNode true
                    args '-u root'
                }
            }
            steps {
                sh '''
                    rpm -ivh ${PACKAGE_NAME}-*.rpm
                    count_files
                    rpm -e ${PACKAGE_NAME}
                '''
            }
        }

        stage('Test DEB Installation') {
            agent {
                docker {
                    image 'ubuntu:latest'
                    reuseNode true
                    args '-u root'
                }
            }
            steps {
                sh '''
                    dpkg -i ${PACKAGE_NAME}_*.deb || apt-get install -f -y
                    count_files
                    apt-get remove -y ${PACKAGE_NAME}
                '''
            }
        }

        stage('Publish Packages') {
            steps {
                sh """
                    set -eu

                    mkdir -p /var/package-repository/deb
                    mkdir -p /var/package-repository/rpm

                    cp ./*.deb /var/package-repository/deb/
                    cp ./*.rpm /var/package-repository/rpm/

                    docker run --rm \
                        -v linux-lab-scripts_package-repository:/repo \
                        debian:stable-slim sh -c '
                            apt-get update &&
                            apt-get install -y --no-install-recommends dpkg-dev &&
                            cd /repo/deb &&
                            dpkg-scanpackages --multiversion . /dev/null > Packages &&
                            gzip -9c Packages > Packages.gz &&
                            rm Packages &&
                            chown -R 1000:1000 /repo/deb
                        '

                    docker run --rm \
                        -v linux-lab-scripts_package-repository:/repo \
                        fedora:latest sh -c '
                            dnf install -y createrepo_c &&
                            createrepo_c --update /repo/rpm &&
                            chown -R 1000:1000 /repo/rpm
                        '

                    echo "DEB and RPM packages published successfully."
                """
            }
        }


        stage('Tag Release') {
            steps {
                withCredentials([usernamePassword(credentialsId: 'github-token', usernameVariable: 'GIT_USER', passwordVariable: 'GIT_TOKEN')]) {
                    sh '''
                        TAG="jenkins-${PACKAGE_VERSION}-build${BUILD_NUMBER}"
                        git -c user.name="Jenkins" -c user.email="jenkins@localhost" tag -a "$TAG" -m "Jenkins build ${BUILD_NUMBER}"
                        git push "https://${GIT_USER}:${GIT_TOKEN}@github.com/Viktoria-oss/linux-lab-scripts.git" "$TAG"
                    '''
                }
            }
        }
    }

    post {
        success {
            archiveArtifacts artifacts: '*.rpm, *.deb'
            echo 'Build completed successfully!'

            emailext(
                to: 'vikapodtergera@gmail.com',
                subject: "SUCCESS: ${env.JOB_NAME} #${env.BUILD_NUMBER}",
                mimeType: 'text/html',
                body: """
                    <h2>Build completed successfully!</h2>
                    <p>Job: ${env.JOB_NAME}</p>
                    <p>Build: #${env.BUILD_NUMBER}</p>
                    <p>Result: SUCCESS</p>
                    <p><a href="${env.BUILD_URL}">Open build in Jenkins</a></p>
                """
            )
        }
        failure {
            echo 'Build failed!'

            emailext(
                to: 'vikapodtergera@gmail.com',
                subject: "FAILURE: ${env.JOB_NAME} #${env.BUILD_NUMBER}",
                mimeType: 'text/html',
                body: """
                    <h2>Build failed!</h2>
                    <p>Job: ${env.JOB_NAME}</p>
                    <p>Build: #${env.BUILD_NUMBER}</p>
                    <p>Result: FAILURE</p>
                    <p><a href="${env.BUILD_URL}console">Open build console</a></p>
                """
            )
        }
        cleanup {
            cleanWs()
        }
    }
}
