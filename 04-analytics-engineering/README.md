# Analytics Engineering

Transform raw 2026 NYC Taxi data into tested, documented analytical models using dbt Core and DuckDB locally, led by Juan Manuel Perafan. No dbt Cloud or BigQuery account is required.

## Units

1. [Setting Up dbt Core and DuckDB](01-setting-up-dbt-core-and-duckdb.md) - Install `dbt-core` and `dbt-duckdb` locally, configure `profiles.yml`, and verify the project connection.
2. [Facts, Dimensions, and Grain](02-facts-dimensions-and-grain.md) - Define table grain, separate fact events from dimension attributes, and avoid fan-out joins.
3. [Sources, Staging, and Data Marts](03-sources-staging-and-data-marts.md) - Structure a dbt project with `sources.yml`, standardized staging models, intermediate transforms, and business marts.
4. [Incremental Models and Source Freshness](04-incremental-models-and-source-freshness.md) - Build incremental models for growing taxi datasets and monitor upstream data freshness.
5. [Data Quality and Model Contracts](05-data-quality-and-model-contracts.md) - Enforce schema tests, unit tests, and dbt model contracts to catch breaking changes early.
6. [Guardrails for AI-Assisted dbt Changes](06-guardrails-for-ai-assisted-dbt-changes.md) - Review, test, and constrain AI-generated SQL and YAML changes before merging into production models.

## Setup guides

* [Local setup (DuckDB + dbt Core)](setup/local_setup.md)
* [DuckDB troubleshooting](setup/duckdb_troubleshooting.md)

## Companion files

* [`taxi_rides_ny/`](taxi_rides_ny/) — companion dbt project
* [SQL refresher](refreshers/SQL.md)

# Community notes

<details>
<summary>Did you take notes? You can share them here</summary>

* [Slides used in previous years](https://docs.google.com/presentation/d/1xSll_jv0T8JF4rYZvLHfkJXYqUjPtThA/edit?usp=sharing&ouid=114544032874539580154&rtpof=true&sd=true)
* [Notes by Alvaro Navas](https://github.com/ziritrion/dataeng-zoomcamp/blob/main/notes/4_analytics.md)
* [Sandy's DE learning blog](https://learningdataengineering540969211.wordpress.com/2022/02/17/week-4-setting-up-dbt-cloud-with-bigquery/)
* [Notes by Victor Padilha](https://github.com/padilha/de-zoomcamp/tree/master/week4)
* [Marcos Torregrosa's blog (spanish)](https://www.n4gash.com/2023/data-engineering-zoomcamp-semana-4/)
* [Notes by froukje](https://github.com/froukje/de-zoomcamp/blob/main/week_4_analytics_engineering/notes/notes_week_04.md)
* [Notes by Alain Boisvert](https://github.com/boisalai/de-zoomcamp-2023/blob/main/week4.md)
* [Setting up Prefect with dbt by Vera](https://medium.com/@verazabeida/zoomcamp-week-5-5b6a9d53a3a0)
* [Blog by Xia He-Bleinagel](https://xiahe-bleinagel.com/2023/02/week-4-data-engineering-zoomcamp-notes-analytics-engineering-and-dbt/)
* [Setting up DBT with BigQuery by Tofag](https://medium.com/@fagbuyit/setting-up-your-dbt-cloud-dej-9-d18e5b7c96ba)
* [Blog post by Dewi Oktaviani](https://medium.com/@oktavianidewi/de-zoomcamp-2023-learning-week-4-analytics-engineering-with-dbt-53f781803d3e)
* [Notes from Vincenzo Galante](https://binchentso.notion.site/Data-Talks-Club-Data-Engineering-Zoomcamp-8699af8e7ff94ec49e6f9bdec8eb69fd)
* [Notes from Balaji](https://github.com/Balajirvp/DE-Zoomcamp/blob/main/Week%204/Data%20Engineering%20Zoomcamp%20Week%204.ipynb)
* [Notes by Linda](https://github.com/inner-outer-space/de-zoomcamp-2024/blob/main/4-analytics-engineering/readme.md)
* [2024 - Videos transcript week4](https://drive.google.com/drive/folders/1V2sHWOotPEMQTdMT4IMki1fbMPTn3jOP?usp=drive)
* [Blog Post](https://www.jonahboliver.com/blog/de-zc-w4) by Jonah Oliver
* [2025 Notes by Manuel Guerra](https://github.com/ManuelGuerra1987/data-engineering-zoomcamp-notes/blob/main/4_Analytics-Engineering/README.md)
* [2025 Notes by Horeb SEIDOU](https://spotted-hardhat-eea.notion.site/Week-4-Analytics-Engineering-18929780dc4a808692e4e0ee488bf49c?pvs=74)
* [2025 Notes by Daniel Lachner](https://github.com/mossdet/dlp_data_eng/blob/main/Notes/04_01_Analytics_Engineering.pdf)
* [2026 Notes by Sharad K. Gupta](https://github.com/sharadgupta27/data-engineering/blob/main/Notes/dbt_commands.md)
* [Analytical Engineering overview](https://github.com/khanhnguyen7802/DataEngineer101/tree/main/week4-analytics-engineering#readme) 
* [2026 Notes about dbt](https://github.com/khanhnguyen7802/DataEngineer101/blob/main/week4-analytics-engineering/dbt_installation.md) | [dbt + Duckdb setup using Docker](https://github.com/khanhnguyen7802/DataEngineer101/blob/main/week4-analytics-engineering/dbt_installation.md) by Khanh Nguyen
* Add your notes here (above this line)

</details>

## Previous Cohort Materials

Related material from the previous cohort:

- [2026 archived Analytics Engineering module][archived-module]

[archived-module]: ../cohorts/2026/04-analytics-engineering/README.md
