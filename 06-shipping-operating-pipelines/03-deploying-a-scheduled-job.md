# Deploying a Scheduled Job

## Overview

Once tested and packaged, a pipeline needs to run reliably on a schedule. In this lesson, you deploy your containerized job to a scheduled runner (locally, via GitHub Actions cron, or a container host).

## Topics Covered

- Choosing a deployment target for scheduled container jobs
- Managing secrets, credentials, and persistent storage locations
- Versioning images and rolling out updates safely
- Verifying the first scheduled execution end-to-end
