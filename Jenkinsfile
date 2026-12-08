pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo 'Source code checkout successful'
            }
        }

        stage('Build Docker Image') {
            steps {
                echo 'Building Flask application Docker image'
                sh 'docker build -t shop:${BUILD_NUMBER} .'
            }
        }

        stage('Verify Docker Image') {
            steps {
                sh 'docker images shop'
            }
        }
    }
}