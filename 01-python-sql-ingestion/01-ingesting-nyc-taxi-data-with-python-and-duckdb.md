# Ingesting NYC Taxi Data with Python and DuckDB

## Overview

In this lesson, you set up a local-first analytical workspace using Python and DuckDB, then ingest 2026 NYC Taxi trip records (Parquet) and the taxi zone lookup CSV into a persistent DuckDB database.

## Topics Covered

- Working with 2026 NYC Taxi trip data locally without cloud dependencies
- Installing and connecting to DuckDB from Python
- Reading Parquet and CSV files directly with DuckDB SQL and Python
- Materializing raw tables in a local `.duckdb` file for fast iteration
- Parameterizing ingestion by taxi service and month
