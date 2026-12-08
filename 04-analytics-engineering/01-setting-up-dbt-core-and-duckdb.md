# Setting Up dbt Core and DuckDB

## Overview

In this lesson, you set up a local-first dbt Core project backed by DuckDB using `uv`, without requiring dbt Cloud or a cloud data warehouse.

## Topics Covered

- Installing `dbt-core` and `dbt-duckdb` in a reproducible `uv` environment
- Configuring `dbt_project.yml` and `profiles.yml` with `dev` and `prod` targets
- Pointing dbt at your local 2026 NYC Taxi DuckDB database
- Verifying the setup with `dbt debug` and `dbt compile`
