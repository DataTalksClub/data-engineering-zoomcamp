# Scheduling the Taxi Pipeline

## Overview

In this lesson, you wire the 2026 NYC Taxi ingestion and DuckDB check scripts from Module 1 into a scheduled workflow parameterized by logical execution date.

## Topics Covered

- Passing execution dates and taxi service parameters into workflow tasks
- Configuring cron or interval schedules in your chosen orchestrator
- Chaining raw file download, DuckDB load, and raw-data validation tasks
- Observing scheduled runs locally
