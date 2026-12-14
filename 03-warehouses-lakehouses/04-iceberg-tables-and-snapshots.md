# Iceberg Tables and Snapshots

## Overview

Plain Parquet directories struggle with concurrent writes, partial updates, and schema changes. Apache Iceberg solves this with a metadata layer over Parquet. In this lesson, you explore Iceberg tables and snapshots locally.

## Topics Covered

- Iceberg table anatomy: metadata files, manifest lists, manifests, and data files
- Snapshot isolation and ACID commits on object storage
- Time travel queries across historical snapshots
- Safe schema evolution and hidden partitioning
