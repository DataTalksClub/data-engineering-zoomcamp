# SQL Joins, Aggregations, and Window Functions

## Overview

Once raw 2026 NYC Taxi data is loaded into DuckDB, you use analytical SQL to combine trip records with zone metadata, summarize metrics, and compute rankings and rolling calculations.

## Topics Covered

- Joining trip records with `taxi_zone_lookup` to enrich pickup and dropoff locations
- Grouping and aggregating trip counts, distances, and revenue by zone and time
- Structuring readable multi-step queries with Common Table Expressions (CTEs)
- Applying window functions (`ROW_NUMBER`, `RANK`, `SUM() OVER`, `LAG`) for per-zone and time-series analysis
