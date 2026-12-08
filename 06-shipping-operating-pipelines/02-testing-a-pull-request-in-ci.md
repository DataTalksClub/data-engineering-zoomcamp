# Testing a Pull Request in CI

## Overview

Continuous Integration catches broken SQL, failing data checks, and packaging errors before code reaches `main`. In this lesson, you build a GitHub Actions workflow that tests every pull request.

## Topics Covered

- Setting up a GitHub Actions workflow triggered on `pull_request`
- Running Python unit tests, linters, and `dbt test` / `bruin validate` against sample fixture data
- Building the Docker image in CI to verify the container starts and passes a smoke check
- Enforcing green CI checks before merging
