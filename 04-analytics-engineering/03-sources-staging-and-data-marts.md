# Sources, Staging, and Data Marts

## Overview

Organizing models into clear layers keeps SQL maintainable as a project grows. In this lesson, you declare raw DuckDB tables as dbt sources, build staging models, and expose clean data marts.

## Topics Covered

- Declaring raw tables in `sources.yml` and referencing them with `source()`
- Standardizing column names, types, and filters in `staging/` views
- Composing downstream models with `ref()` and `dbt_utils` / Jinja macros
- Materializing business-ready `marts/` tables for analytics
