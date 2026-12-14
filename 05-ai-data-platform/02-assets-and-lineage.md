# Assets and Lineage

## Overview

Every step in a Bruin pipeline is an asset with declared inputs, materialization strategy, and quality checks. In this lesson, you structure assets and inspect the resulting dependency graph and lineage.

## Topics Covered

- Authoring SQL, Python, and `ingestr` assets with frontmatter metadata
- Declaring `depends:` relationships and materialization strategies (`create+replace`, `append`, `time_interval`)
- Adding built-in and custom column quality checks
- Inspecting asset dependencies and lineage with `bruin lineage`
