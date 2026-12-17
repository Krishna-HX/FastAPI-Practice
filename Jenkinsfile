pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                bat 'python -m pip install -r requirements.txt'
            }
        }

        stage('Test') {
            steps {
                bat 'python -m pytest'
            }
        }

        stage('Deploy') {
            environment {
                RENDER_DEPLOY_HOOK = credentials('RENDER_DEPLOY_HOOK')
            }
            steps {
                bat '@curl --fail -X POST "%RENDER_DEPLOY_HOOK%"'
            }
        }
    }
}