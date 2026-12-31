pipeline {
    agent any
    triggers {
        pollSCM('H/5 * * * *')
    }
    options {
        disableConcurrentBuilds()
    }
    stages {
        stage('Checkout') {
            steps {
                deleteDir()
                checkout scm
            }
        }
        stage('Test calc') {
            steps {
                dir('maven/calc') {
                    sh 'mvn -B clean package'
                }
            }
        }
        stage('Build WAR') {
            steps {
                dir('maven/hello-web') {
                    sh 'echo "$BUILD_NUMBER" > src/main/webapp/version.txt'
                    sh 'mvn -B versions:set -DnewVersion=1.0.$BUILD_NUMBER -DgenerateBackupPoms=false'
                    withCredentials([usernamePassword(credentialsId: 'reposilite-jenkins', usernameVariable: 'REPO_USER', passwordVariable: 'REPO_PASS')]) {
                        sh 'mvn -B -s ../../ci/settings.xml clean deploy'
                    }
                }
            }
        }
        stage('Deploy') {
            steps {
                dir('ansible') {
                    withCredentials([
                        sshUserPrivateKey(credentialsId: 'vm2-deploy-key', keyFileVariable: 'SSH_KEY'),
                        string(credentialsId: 'ansible-vault-pass', variable: 'VAULT_PASS')
                    ]) {
                        sh 'ansible-playbook -i inventory.yml deploy-ci.yml --private-key "$SSH_KEY" -e ansible_user=cideploy -e app_build="$BUILD_NUMBER" --vault-password-file ./vault-pass.sh'
                    }
                }
            }
        }
        stage('Smoke test') {
            steps {
                dir('python') {
                    sh 'python3 smoke_test.py'
                }
            }
        }
    }
    post {
        always {
            junit 'maven/calc/target/surefire-reports/*.xml'
            archiveArtifacts artifacts: 'python/smoke_result.json', allowEmptyArchive: true
        }
        success {
            archiveArtifacts 'maven/calc/target/*.jar, maven/hello-web/target/*.war'
        }
    }
}
