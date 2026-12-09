# Workflow Orchestration

Learn how to turn standalone ingestion and SQL scripts into reliable, scheduled workflows. Tool choice is open — use an orchestrator of your choice (such as Kestra, Airflow, Prefect, Dagster, or Mage) with the local-first 2026 NYC Taxi pipeline.

## Units

1. [Tasks, Dependencies, and Schedules](01-tasks-dependencies-and-schedules.md) - Model a pipeline as discrete tasks with explicit upstream/downstream dependencies and schedule triggers.
2. [Scheduling the Taxi Pipeline](02-scheduling-the-taxi-pipeline.md) - Parameterize the 2026 NYC Taxi ingestion workflow by execution date and run it on a schedule.
3. [Retries and Safe Reruns](03-retries-and-safe-reruns.md) - Configure automatic retries and design idempotent loads so reruns never duplicate data.
4. [Backfilling a Missing Month](04-backfilling-a-missing-month.md) - Reprocess historical or missed 2026 monthly partitions cleanly using backfill runs.
5. [Debugging a Failed Run](05-debugging-a-failed-run.md) - Inspect task logs, execution state, and inputs to diagnose and recover from pipeline failures.

## Previous edition

The [previous edition's lessons and examples](https://github.com/DataTalksClub/data-engineering-zoomcamp/blob/7cd81ea554641cb389204a509a1273f58ca8e33b/02-workflow-orchestration/README.md) use Kestra and remain available for self-paced study.

## Previous Cohort Materials

Related material from the previous cohort:

- [2026 archived Workflow Orchestration module][archived-module]

[archived-module]: ../cohorts/2026/02-workflow-orchestration/README.md
