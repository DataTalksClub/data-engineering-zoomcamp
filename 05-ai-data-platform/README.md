# AI Data Platform

Build and operate unified local-first data pipelines with [Bruin](https://getbruin.com/), combine asset lineage with AI-assisted diagnostics, and publish trusted datasets for downstream AI workflows.

## Units

1. [Building a Pipeline with Bruin](01-building-a-pipeline-with-bruin.md) - Initialize a Bruin project, configure a local DuckDB connection, and run an end-to-end 2026 NYC Taxi pipeline.
2. [Assets and Lineage](02-assets-and-lineage.md) - Define SQL, Python, and ingestion assets with explicit dependencies, quality checks, and column-level lineage.
3. [Diagnosing a Failed Run with an AI Agent](03-diagnosing-a-failed-run-with-an-ai-agent.md) - Connect an AI agent (via Bruin MCP or CLI) to inspect logs, lineage, and data state when a pipeline run fails.
4. [Reviewing and Validating Agent Changes](04-reviewing-and-validating-agent-changes.md) - Verify agent-authored pipeline fixes using `bruin validate`, quality checks, and dry/scoped runs before accepting changes.
5. [Publishing Trusted Data for AI](05-publishing-trusted-data-for-ai.md) - Expose documented, quality-checked marts and metadata so AI applications and analysts query reliable data.

## Optional Resources

* [Previous Bruin module materials](../05-data-platforms/) - Earlier Bruin core-concept and cloud deployment lessons kept available as reference material.

# Community notes

<details>
<summary>Did you take notes? You can share them here</summary>

* Add your notes here (above this line)

</details>

## Previous Cohort Materials

Related material from the previous cohort:

- [2026 archived Data Platforms module][archived-module]

[archived-module]: ../cohorts/2026/05-data-platforms/README.md
