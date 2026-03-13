pipeline {
    agent any

    triggers {
        pollSCM('* * * * *')
    }

    environment {
        IMAGE_NAME = 'iris-app'
        CONTAINER_NAME = 'iris-app-container'
        PORT = '5000'
    }

    stages {
        stage('Clone') {
            steps {
                checkout scm
            }
        }

        stage('Build') {
            steps {
                sh 'docker build -t $IMAGE_NAME .'
            }
        }

        stage('Test') {
            steps {
                sh '''
                    docker run --rm $IMAGE_NAME python -c "
from sklearn.datasets import load_iris
iris = load_iris()
assert len(iris.data) == 150, 'Expected 150 samples'
print('Test passed: iris data loaded successfully')
"
                '''
            }
        }

        stage('Deploy') {
            steps {
                sh '''
                    docker stop $CONTAINER_NAME || true
                    docker rm $CONTAINER_NAME || true
                    docker run -d --name $CONTAINER_NAME -p $PORT:5000 $IMAGE_NAME
                '''
            }
        }
    }

    post {
        success {
            echo "App running at http://localhost:${PORT}"
        }
        failure {
            sh 'docker stop $CONTAINER_NAME 2>/dev/null || true'
            sh 'docker rm $CONTAINER_NAME 2>/dev/null || true'
        }
        always {
            echo "Build finished with status: ${currentBuild.currentResult}"
        }
    }
}
