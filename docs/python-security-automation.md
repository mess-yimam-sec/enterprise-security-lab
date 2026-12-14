# Python Security Automation – AWS CloudTrail

## Overview

As part of the Enterprise Security Lab, this milestone introduces Python-based security automation focused on AWS CloudTrail event monitoring, security detection, event analysis, and reporting.

The objective is to develop practical Python skills while building reusable components that can support cloud security investigations and future incident response automation.

## Technology Stack

- Python 3
- AWS Boto3
- AWS CloudTrail
- AWS CLI
- CSV reporting
- Git and GitHub

## Progress and Implementation

### 1. AWS CloudTrail Retrieval Exercises

- Established Python connectivity to AWS using Boto3.
- Practiced retrieving CloudTrail Event History using `lookup_events()`.
- Worked with returned event data using Python dictionaries and lists.

### 2. Sensitive Event Detection

Developed a reusable detection function to identify selected sensitive AWS API activities:

- `DeleteTrail`
- `StopLogging`
- `CreateAccessKey`

The detection function processes event records and returns the number of matching events along with the findings.

### 3. Severity Classification

Developed a separate reusable Python function to classify selected actions:

| AWS API action | Lab classification |
|---|---|
| DeleteTrail | High |
| StopLogging | High |
| CreateAccessKey | Medium |
| Other actions | Unclassified |

These are illustrative lab classifications, not universal incident severity ratings.

### 4. Finding Enrichment and Security Reporting

Integrated the detection and classification components into a sample-based reporting workflow.

The implementation:

- Passes detected events between separate Python modules.
- Assigns severity classifications to detected findings.
- Enriches findings with a `Severity` field.
- Preserves original event dictionaries by copying records before enrichment.
- Generates a structured security investigation report.
- Returns the reported finding count and enriched findings.

### 5. Python Development and Modular Design

Applied and practiced:

- Functions, parameters, and arguments.
- Return values and multiple-value returns.
- Lists and dictionaries.
- Loops and conditional statements.
- Importing and reusing functions across Python modules.
- Separating detection, classification, and reporting responsibilities.

## Current Status

The initial Python security automation workflow has been implemented and tested using sample CloudTrail-style event records.

The integrated workflow successfully identifies selected sensitive activities, assigns severity classifications, enriches findings, and generates a security investigation report.

Standalone CloudTrail retrieval and CSV reporting exercises have also been developed.

**Current limitation:** The integrated detection and reporting workflow has not yet been connected to live CloudTrail events. Its successful end-to-end test currently uses sample event data.

## Next Steps

1. Connect the integrated detection workflow to real CloudTrail events using Boto3.
2. Validate detection and classification against actual AWS event records.
3. Implement severity-based filtering and reporting.
4. Expand detection rules to cover additional security-relevant AWS activities.
5. Develop automated security alerting.
6. Explore incident investigation and response automation.

## Relationship to Enterprise Security Lab

This work builds on the existing AWS IAM, STS, least-privilege access, GitHub OIDC federation, Terraform infrastructure, and CI/CD foundation.

The long-term objective is to develop a practical AWS security environment combining infrastructure as code, cloud monitoring, Python automation, and incident response capabilities.

**Repository:** https://github.com/mess-yimam-sec/enterprise-security-lab