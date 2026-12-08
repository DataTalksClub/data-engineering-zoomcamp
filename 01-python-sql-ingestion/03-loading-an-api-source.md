# Loading an API Source

## Overview

Not all data arrives as static Parquet files. In this lesson, you write a Python ingestion script that fetches paginated JSON records from an HTTP API and loads them into DuckDB alongside your NYC Taxi tables.

## Topics Covered

- Making resilient HTTP requests with timeouts and status handling
- Handling pagination and normalizing nested JSON payloads
- Writing API records into DuckDB tables with explicit schemas
- Making repeated loads idempotent for incremental runs
