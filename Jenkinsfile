pipeline {
    agent any

    environment {
        IMAGE_NAME = "house-price-gbr"
    }

    stages {
        stage('Checkout Data & Code') {
            steps {
                checkout scm
            }
        }

        stage('Build Image') {
            steps {
                sh "docker build -t ${IMAGE_NAME}:latest ."
            }
        }

        stage('Run Model Container') {
            steps {
                sh """
                docker run --rm \
                  -v "\$PWD/ML_Model/data_set:/app/ML_Model/data_set" \
                  -v "\$PWD/ML_Model/src/gbr.pkl:/app/ML_Model/src/gbr.pkl" \
                  ${IMAGE_NAME}:latest
                """
            }
        }
    }
}
