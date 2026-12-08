# Monitoring and Recovering a Failed Run

## Overview

Operating a pipeline means detecting failures quickly and recovering without corrupting downstream data. In this lesson, you add basic observability and practice a structured recovery playbook.

## Topics Covered

- Emitting structured logs, row-count metrics, and run summaries
- Configuring failure alerts (Slack, email, or webhook) and freshness alarms
- Diagnosing a failed scheduled run and checking for partial writes
- Executing an idempotent rerun or backfill to restore downstream state
