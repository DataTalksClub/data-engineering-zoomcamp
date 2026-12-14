# Retries and Safe Reruns

## Overview

Transient network errors and partial loads happen in real pipelines. This lesson covers configuring task retries and writing idempotent DuckDB loads so re-running a task or workflow always produces the same clean state.

## Topics Covered

- Configuring retry counts, backoff delays, and timeout policies
- Making loads idempotent (partition replacement, delete-before-insert, or merge)
- Avoiding duplicate rows when a failed run is retried
- Testing safe reruns locally
