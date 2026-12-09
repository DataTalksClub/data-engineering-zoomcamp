# Warehouses and Lakehouses

Explore how analytical storage works under the hood—from columnar Parquet files and query plans to object storage, Apache Iceberg tables, and catalogs—using portable, local-first tooling without requiring BigQuery.

## Units

1. [Warehouses, Lakes, and Lakehouses](01-warehouses-lakes-and-lakehouses.md) - Compare data warehouses, data lakes, and lakehouse architectures and when each fits.
2. [Querying Parquet and Reading Query Plans](02-querying-parquet-and-reading-query-plans.md) - Inspect Parquet row groups and column statistics, and read DuckDB `EXPLAIN` query plans.
3. [Object Storage, Access, and Cost](03-object-storage-access-and-cost.md) - Understand S3-compatible object storage, partitioning layouts, access patterns, and egress/scan cost drivers.
4. [Iceberg Tables and Snapshots](04-iceberg-tables-and-snapshots.md) - Work with Apache Iceberg metadata, ACID commits, time travel via snapshots, and schema evolution.
5. [Catalogs](05-catalogs.md) - Learn how table catalogs coordinate table discovery, atomic commits, and multi-engine access.

## Optional Resources

* [Previous BigQuery Data Warehouse materials](../03-data-warehouse/) - Legacy BigQuery and GCS lessons kept available as optional reference material.

## Previous Cohort Materials

Related material from the previous cohort:

- [2026 archived Data Warehouse module][archived-module]

[archived-module]: ../cohorts/2026/03-data-warehouse/README.md
