# Data Quality and Model Contracts

## Overview

Tests and contracts turn implicit assumptions about your models into automated checks that run on every `dbt build`.

## Topics Covered

- Writing generic schema tests (`not_null`, `unique`, `accepted_values`, `relationships`) and singular SQL tests
- Testing transformation logic in isolation with dbt unit tests
- Enforcing column names and data types with `contract: {enforced: true}`
- Documenting models and columns in YAML and generating dbt docs
