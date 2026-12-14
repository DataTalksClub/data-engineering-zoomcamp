# Reviewing and Validating Agent Changes

## Overview

An agent's proposed fix is only trustworthy once validated against the pipeline contract and real data. This lesson covers the review and verification loop for AI-generated pipeline changes.

## Topics Covered

- Running `bruin validate` to verify syntax, dependencies, and configuration
- Inspecting diffs to ensure the agent did not weaken quality checks or alter grain
- Re-running the affected asset and downstream dependents with `bruin run`
- Confirming row counts and quality assertions pass after the change
