pipeline {
    agent any

    options {
        timestamps()
        disableConcurrentBuilds()
    }

    environment {
        VENV = '.venv'
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Setup Python Environment') {
            steps {
                bat '''
                    py -3.12 -m venv %VENV%
                    %VENV%\\Scripts\\python.exe -m pip install --upgrade pip
                '''
            }
        }

        stage('Install Dependencies') {
            steps {
                bat '''
                    %VENV%\\Scripts\\python.exe -m pip install -r requirements.txt
                '''
            }
        }

        stage('Run API and Database Tests') {
            steps {
                withCredentials([
                    string(
                        credentialsId: 'mysql-db-password',
                        variable: 'DB_PASSWORD'
                    )
                ]) {
                    bat '''
                        if not exist reports mkdir reports
                        if not exist allure-results mkdir allure-results

                        %VENV%\\Scripts\\python.exe -m pytest tests ^
                            --alluredir=allure-results ^
                            --html=reports/report.html ^
                            --self-contained-html
                    '''
                }
            }
        }
    }

    post {
        always {
            publishHTML(target: [
                reportDir: 'reports',
                reportFiles: 'report.html',
                reportName: 'API Database Test Report',
                keepAll: true,
                alwaysLinkToLastBuild: true,
                allowMissing: true
            ])

            allure([
                results: [[path: 'allure-results']],
                includeProperties: false,
                jdk: '',
                properties: [],
                reportBuildPolicy: 'ALWAYS'
            ])

            jiraSendBuildInfo branch: 'main',
                site: 'azharullamohammed2.atlassian.net'
        }
    }
}
