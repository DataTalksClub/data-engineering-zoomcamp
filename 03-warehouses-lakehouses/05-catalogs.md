# Catalogs

## Overview

A table catalog is the source of truth that maps table names to their current Iceberg metadata pointer and coordinates atomic updates across engines.

## Topics Covered

- Why a catalog is needed for atomic pointer swaps and multi-engine interoperability
- Comparing catalog types: SQLite/Postgres/REST catalogs (such as Polaris) and cloud catalogs
- Registering and querying Iceberg tables through a catalog
- Governance, namespaces, and separating storage from catalog metadata
