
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

        stage('Determine Test Suite') {
            steps {
                script {
                    def commitMessage = bat(
                        script: '@git log -1 --pretty=%%s',
                        returnStdout: true
                    ).trim()

                    echo "Commit Message: ${commitMessage}"

                    // Default test suite
                    env.TEST_SUITE = 'all'

                    // Identify requested suite from commit message
                    def matcher = (commitMessage =~ /(?i)\[(smoke|sanity|regression|all)\]/)

                    if (matcher.find()) {
                        env.TEST_SUITE = matcher.group(1).toLowerCase()
                    }

                    echo "Selected Test Suite: ${env.TEST_SUITE}"
                }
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
                    script {

                        def markerOption = ''

                        if (env.TEST_SUITE != 'all') {
                            markerOption = "-m ${env.TEST_SUITE}"
                        }

                        echo "Executing ${env.TEST_SUITE} Test Suite"

                        bat """
                            if not exist reports mkdir reports
                            if not exist allure-results mkdir allure-results

                            %VENV%\\Scripts\\python.exe -m pytest tests ${markerOption} --reruns 2 --reruns-delay 1 --alluredir=allure-results --junitxml=reports/junit-results.xml --html=reports/report.html --self-contained-html
                        """
                    }
                }
            }
        }
    }

    post {
        always {

            // Publish HTML test report
            publishHTML(target: [
                reportDir: 'reports',
                reportFiles: 'report.html',
                reportName: 'API Database Test Report',
                keepAll: true,
                alwaysLinkToLastBuild: true,
                allowMissing: true
            ])

            // Publish Allure report
            allure([
                results: [[path: 'allure-results']],
                includeProperties: false,
                jdk: '',
                properties: [],
                reportBuildPolicy: 'ALWAYS'
            ])

            script {

                // Identify Jira issue
                if (env.BRANCH_NAME == 'main') {

                    def commitMessage = bat(
                        script: '@git log -1 --pretty=%%B',
                        returnStdout: true
                    ).trim()

                    echo "Commit Message: ${commitMessage}"

                    def matcher = commitMessage =~ /(?i)\b([A-Z][A-Z0-9]*-\d+)\b/

                    env.JIRA_ISSUE_KEY = matcher.find()
                        ? matcher.group(1).toUpperCase()
                        : ''

                } else {

                    def branchMatcher = env.BRANCH_NAME =~ /(?i)([A-Z][A-Z0-9]*-\d+)/

                    if (branchMatcher.find()) {
                        env.JIRA_ISSUE_KEY = branchMatcher.group(1).toUpperCase()
                        echo "Detected Jira Issue: ${env.JIRA_ISSUE_KEY}"
                    } else {
                        env.JIRA_ISSUE_KEY = ''
                        echo 'No Jira issue found'
                    }
                }

                // Send Jenkins build information to Jira
                jiraSendBuildInfo(
                    site: 'azharullamohammed2.atlassian.net',
                    branch: env.BRANCH_NAME ?: 'main'
                )

                // Post test execution summary to Jira
                if (fileExists('reports/junit-results.xml')) {

                    withEnv([
                        "PIPELINE_RESULT=${currentBuild.currentResult ?: 'UNKNOWN'}",
                        "JIRA_ISSUE_KEY=${env.JIRA_ISSUE_KEY}"
                    ]) {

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
