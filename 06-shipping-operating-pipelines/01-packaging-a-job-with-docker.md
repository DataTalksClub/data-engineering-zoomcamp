# Packaging a Job with Docker

## Overview

A data job should run identically on your laptop, in CI, and in production. In this lesson, you package your ingestion and transformation pipeline into a lean, reproducible Docker image.

## Topics Covered

- Writing a `Dockerfile` with `uv` for fast, locked dependency installation
- Passing runtime configuration via environment variables instead of hardcoded paths
- Mounting volumes for local DuckDB/Parquet data during container runs
- Running and verifying the containerized pipeline locally
