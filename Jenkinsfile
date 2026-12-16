pipeline {
    agent any

    environment {
        IMAGE_NAME = 'devops-flask-app'
        IMAGE_TAG = "${BUILD_NUMBER}"
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install dependencies') {
            steps {
                sh 'python3 -m venv .venv'
                sh '. .venv/bin/activate && pip install --upgrade pip && pip install -r requirements.txt'
            }
        }

        stage('Unit tests') {
            steps {
                sh '''
                    mkdir -p reports
                    . .venv/bin/activate
                    export PYTHONPATH="$WORKSPACE"
                    python -m pytest -q --junitxml=reports/test-results.xml
                '''
            }
        }

        stage('Build Docker image') {
            steps {
                sh 'docker build -t $IMAGE_NAME:$IMAGE_TAG .'
            }
        }

        stage('Smoke test container') {
            steps {
                sh '''
                    docker rm -f devops-smoke-test || true
                    docker run -d --name devops-smoke-test -p 5001:5000 $IMAGE_NAME:$IMAGE_TAG

                    for i in $(seq 1 20); do
                        if curl -fsS http://jenkins-docker:5001/health; then break; fi
                        sleep 2
                    done

                    curl -fsS http://jenkins-docker:5001/health
                    docker rm -f devops-smoke-test
                '''
            }
        }
    }

    post {
        always {
            junit allowEmptyResults: true, testResults: 'reports/*.xml'
        }
        success {
            echo 'CI pipeline completed successfully.'
        }
        failure {
            echo 'Pipeline failed. Check the stage logs.'
        }
    }
}
