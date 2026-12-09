# Python, SQL, and Ingestion

Build a portable, local-first ingestion foundation using 2026 NYC Taxi data, Python, DuckDB, Git, and `uv`.

## Units

1. [Ingesting NYC Taxi Data with Python and DuckDB](01-ingesting-nyc-taxi-data-with-python-and-duckdb.md) - Download 2026 NYC Taxi Parquet files and load them into a local DuckDB database with Python.
2. [SQL Joins, Aggregations, and Window Functions](02-sql-joins-aggregations-and-window-functions.md) - Query ingested taxi trips and lookup zones in DuckDB using joins, aggregations, CTEs, and window functions.
3. [Loading an API Source](03-loading-an-api-source.md) - Fetch paginated JSON data from a web API and persist it alongside file-based taxi datasets.
4. [Checking Raw Data](04-checking-raw-data.md) - Validate row counts, schemas, nulls, duplicates, and date ranges before downstream transformations.
5. [Reproducible Ingestion with Git and uv](05-reproducible-ingestion-with-git-and-uv.md) - Pin Python dependencies with `uv`, structure ingestion scripts cleanly, and version-control the project with Git.

## Optional Resources

* [Previous Docker and Terraform materials](../01-docker-terraform/) - Legacy containerization and cloud provisioning lessons kept available as optional reference material.

## Previous Cohort Materials

Related material from the previous cohort:

- [2026 archived Introduction and Prerequisites module][archived-module]

[archived-module]: ../cohorts/2026/01-docker-terraform/README.md
