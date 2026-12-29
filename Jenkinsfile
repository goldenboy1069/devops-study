pipeline {
    agent any
    options {
        skipDefaultCheckout()
    }
    triggers {
        pollSCM('H/5 * * * *')
    }
    stages {
        stage('Checkout') {
            steps {
                deleteDir()
                checkout scm
            }
        }
        stage('Build and test') {
            steps {
                dir('maven/calc') {
                    sh 'mvn -B clean package'
                }
            }
        }
    }
    post {
        always {
            junit 'maven/calc/target/surefire-reports/*.xml'
        }
        success {
            archiveArtifacts 'maven/calc/target/*.jar'
        }
    }
}
