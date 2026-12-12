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

                        %VENV%\\Scripts\\python.exe -m pytest tests --alluredir=allure-results --junitxml=reports/junit-results.xml
                    '''
                }
            }
        }
    }

    post {
    always {
        publishHTML(target: [
            reportDir: 'reports',
            reportFiles: 'report*.html',
            reportName: 'API Database Test Report',
            keepAll: true,
            alwaysLinkToLastBuild: true,
            allowMissing: false
        ])

        allure([
            results: [[path: 'allure-results']],
            includeProperties: false,
            jdk: '',
            properties: [],
            reportBuildPolicy: 'ALWAYS'
        ])

        script {
            def jiraMatcher = (env.BRANCH_NAME =~ /([A-Z]+-\d+)/)

            if (jiraMatcher) {
                env.JIRA_ISSUE_KEY = jiraMatcher[0][1]
                echo "Detected Jira Issue: ${env.JIRA_ISSUE_KEY}"
            } else {
                env.JIRA_ISSUE_KEY = ""
                echo "No Jira issue found in branch name"
            }

        jiraSendBuildInfo(
            site: 'azharullamohammed2.atlassian.net',
//             branch: 'SCRUM-8-main'
            branch: env.BRANCH_NAME)

            if (fileExists('reports/junit-results.xml')) {
                withEnv(["PIPELINE_RESULT=${currentBuild.currentResult ?: 'UNKNOWN'}",
                         "JIRA_ISSUE_KEY=${env.JIRA_ISSUE_KEY}"]) {
                    withCredentials([
                        usernamePassword(
                            credentialsId: 'jira-api-creds',
                            usernameVariable: 'JIRA_EMAIL',
                            passwordVariable: 'JIRA_API_TOKEN'
                        )
                    ]) {
                        bat '''
                            %VENV%\\Scripts\\python.exe scripts\\post_jira_results.py
                        '''
                    }
                }
            } else {
                echo 'JUnit XML not found; skipping Jira test summary comment.'
            }
        }
    }
}
}