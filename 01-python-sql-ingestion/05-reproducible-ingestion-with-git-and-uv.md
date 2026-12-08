# Reproducible Ingestion with Git and uv

## Overview

A pipeline that only works on one machine is hard to maintain or share. In this lesson, you package your ingestion scripts with `uv` for deterministic Python environments and track changes cleanly with Git.

## Topics Covered

- Initializing a Python project with `pyproject.toml` and `uv.lock`
- Running ingestion scripts reproducibly via `uv run`
- Ignoring local data artifacts (`*.duckdb`, `*.parquet`, `.env`) in `.gitignore`
- Structuring commits and project layout for collaboration
