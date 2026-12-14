# Checking Raw Data

## Overview

Before building downstream pipelines, you verify that ingested data matches expectations. This lesson introduces lightweight, local raw-data checks in SQL and Python.

## Topics Covered

- Verifying non-empty loads and expected row counts per partition or month
- Checking column types, null rates, and valid value ranges (e.g., trip distances, timestamps, fare amounts)
- Detecting duplicate records and unexpected date ranges
- Failing fast when raw data checks do not pass
