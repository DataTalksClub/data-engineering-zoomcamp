# Object Storage, Access, and Cost

## Overview

Whether you use local S3-compatible storage (such as MinIO or RustFS) or a cloud bucket, object storage behaves differently from a local filesystem. This lesson covers layout, access control, and cost trade-offs.

## Topics Covered

- Object storage semantics: buckets, keys, immutability, and eventual vs. strong consistency
- Designing prefix layouts and avoiding the small-files problem
- Managing credentials, least-privilege access, and read-only vs. write permissions
- Understanding storage, request, scan, and egress cost drivers
