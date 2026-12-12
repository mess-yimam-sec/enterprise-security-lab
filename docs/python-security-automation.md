# Python Security Automation – AWS CloudTrail

## Overview

As part of the Enterprise Security Lab, this milestone introduces Python-based security automation using AWS Boto3 and CloudTrail.

The objective is to develop practical skills in AWS event monitoring, security detection, event analysis, and incident response automation.

## Technology Stack

- Python 3
- AWS Boto3
- AWS CloudTrail
- AWS CLI
- CSV reporting
- Git and GitHub

## Progress and Implementation

### 1. AWS CloudTrail Integration
- Established Python connectivity to AWS using Boto3.
- Retrieved CloudTrail Event History using `lookup_events()`.
- Processed returned event data using Python dictionaries and lists.

### 2. Sensitive Event Detection
Implemented detection logic for selected AWS API activities:

- `DeleteTrail`
- `StopLogging`
- `CreateAccessKey`

### 3. Severity Classification
Developed a reusable Python function to classify selected actions:

| AWS API action | Lab classification |
|---|---|
| DeleteTrail | High |
| StopLogging | High |
| CreateAccessKey | Medium |
| Other actions | Unclassified |

These are illustrative lab classifications, not universal incident severity ratings.

### 4. Reporting and Python Development
- Practiced structured security reporting and CSV export.
- Organized detection and reporting into separate Python functions and modules.
- Applied function parameters, return values, loops, dictionaries, and conditional statements.

## Current Status

The CloudTrail retrieval, event detection, reporting exercises, and standalone severity classification are implemented.

Detection-to-severity integration and structured event enrichment are still being developed and validated.

## Next Steps

1. Complete integration between event detection and severity classification.
2. Enrich security findings while preserving original CloudTrail records.
3. Implement severity-based filtering and reporting.
4. Develop automated security alerting.
5. Expand detection capabilities using additional AWS security services.
6. Explore incident investigation and response automation.

## Relationship to Enterprise Security Lab

This milestone builds on the existing AWS IAM, STS, least-privilege access, GitHub OIDC federation, Terraform infrastructure, and CI/CD foundation.

The long-term objective is to develop a practical AWS security environment combining infrastructure as code, cloud monitoring, Python automation, and incident response.

**Repository:** https://github.com/mess-yimam-sec/enterprise-security-lab