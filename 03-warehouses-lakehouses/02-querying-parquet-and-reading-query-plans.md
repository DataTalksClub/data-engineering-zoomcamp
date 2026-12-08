# Querying Parquet and Reading Query Plans

## Overview

Fast analytical queries depend on how data is laid out on disk and how the query engine executes them. In this lesson, you query 2026 NYC Taxi Parquet files in DuckDB and read `EXPLAIN` and `EXPLAIN ANALYZE` output.

## Topics Covered

- Parquet internals: row groups, column chunks, dictionary encoding, and min/max statistics
- Projection pushdown and predicate pushdown in practice
- Partitioning and sorting data for pruning
- Reading DuckDB query plans to spot full scans, expensive joins, and spill-to-disk
