pipeline {
    agent any

    environment {
        ACR_LOGIN_SERVER = 'acradhil417.azurecr.io'
        IMAGE_NAME = 'shop'
    }

    stages {
        stage('Checkout') {
            steps {
                echo 'Source code checkout successful'
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t ${ACR_LOGIN_SERVER}/${IMAGE_NAME}:${BUILD_NUMBER} .'
            }
        }

        stage('Push Image to ACR') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'acr-credentials',
                    usernameVariable: 'ACR_USERNAME',
                    passwordVariable: 'ACR_PASSWORD'
                )]) {
                    sh '''
                        echo "$ACR_PASSWORD" | docker login "$ACR_LOGIN_SERVER" --username "$ACR_USERNAME" --password-stdin
                        docker push "$ACR_LOGIN_SERVER/$IMAGE_NAME:$BUILD_NUMBER"
                        docker logout "$ACR_LOGIN_SERVER"
                    '''
                }
            }
        }

        stage('Deploy to AKS') {
            steps {
                withCredentials([file(
                    credentialsId: '13edd026-3f48-4647-9b02-c4b1cc71ae06',
                    variable: 'KUBECONFIG'
                )]) {
                    sh '''
                        kubectl --kubeconfig "$KUBECONFIG" \
                        set image deployment/shop \
                        shop=$ACR_LOGIN_SERVER/$IMAGE_NAME:$BUILD_NUMBER

                        kubectl --kubeconfig "$KUBECONFIG" \
                        rollout status deployment/shop
                    '''
                }
            }
        }
    }
}