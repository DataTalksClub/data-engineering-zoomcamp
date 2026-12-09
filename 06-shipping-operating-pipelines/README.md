# Shipping and Operating Data Pipelines

Take your local-first 2026 NYC Taxi pipeline to production readiness: containerize the job with Docker, validate pull requests in CI, deploy scheduled runs, and monitor and recover from failures.

## Units

1. [Packaging a Job with Docker](01-packaging-a-job-with-docker.md) - Containerize a Python and DuckDB pipeline job with `uv`, multi-stage builds, and environment configuration.
2. [Testing a Pull Request in CI](02-testing-a-pull-request-in-ci.md) - Run automated unit tests, SQL/dbt checks, and smoke runs on pull requests using GitHub Actions.
3. [Deploying a Scheduled Job](03-deploying-a-scheduled-job.md) - Deploy the containerized pipeline to run on a schedule with secrets, persistent storage, and release tags.
4. [Monitoring and Recovering a Failed Run](04-monitoring-and-recovering-a-failed-run.md) - Track run health, alert on failures, inspect logs, and execute safe recovery and backfills.

## Previous Cohort Materials

Related material from the previous cohort:

- [2026 archived Batch Processing module][archived-module]

[archived-module]: ../cohorts/2026/06-batch/README.md
