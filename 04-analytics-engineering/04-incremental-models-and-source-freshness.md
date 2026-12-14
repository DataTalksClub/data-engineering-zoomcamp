# Incremental Models and Source Freshness

## Overview

Rebuilding every table from scratch does not scale as data grows. This lesson covers incremental materializations in dbt Core and freshness checks on upstream raw sources.

## Topics Covered

- Configuring `materialized='incremental'` with `unique_key` and `is_incremental()`
- Choosing append vs. merge / delete+insert strategies in DuckDB
- Running `--full-refresh` when model logic changes
- Configuring `loaded_at_field` and running `dbt source freshness`
