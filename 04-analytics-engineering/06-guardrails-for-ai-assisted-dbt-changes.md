# Guardrails for AI-Assisted dbt Changes

## Overview

AI coding assistants can draft SQL models, YAML tests, and macros quickly, but unreviewed changes can silently alter grain, break contracts, or introduce subtle metric drift. In this lesson, you set up practical guardrails for AI-assisted dbt development.

## Topics Covered

- Reviewing AI-generated SQL for grain changes, join fan-out, and filter regressions
- Using `dbt compile`, `dbt test`, unit tests, and model contracts as automated gates
- Comparing row counts and summary metrics before and after an AI-assisted refactor
- Keeping human-authored documentation and ownership clear in pull requests
