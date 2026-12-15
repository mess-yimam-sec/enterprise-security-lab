# Enterprise Security Lab

**What happens when you build a cloud environment with security in mind from the beginning?**

This is my hands-on Enterprise Security Lab — an evolving AWS environment where I am putting cloud security, identity, infrastructure as code, CI/CD, network monitoring, Python automation, and incident response into practice.

Rather than building isolated demos, I am connecting the pieces so that each layer supports the next one. The environment is being developed incrementally, with each milestone adding another part of the security architecture.

The goal is to move beyond individual AWS services and build a practical understanding of how secure cloud infrastructure is designed, deployed, monitored, and investigated.

## Where the project stands

The lab has progressed from its identity and CI/CD foundation into network security, private infrastructure access, and Python-based security automation.

### Implemented and tested

**Identity and secure access**
- AWS IAM, MFA, and STS authentication.
- IAM roles and least-privilege access.
- GitHub Actions authentication to AWS using OIDC federation.
- Temporary AWS credentials instead of long-lived access keys in CI/CD workflows.

**Infrastructure as Code and CI/CD**
- Terraform-managed AWS networking.
- Protected `main` branch and pull-request workflow.
- Terraform formatting, validation, and planning through GitHub Actions.
- Remote Terraform state in Amazon S3.
- S3 versioning and public-access protection for Terraform state.
- Separate Terraform Plan and Apply security boundaries.
- Dedicated Terraform deployment IAM role.
- Protected deployment environment and approval-controlled infrastructure deployment.

**Network security and monitoring**
- VPC networking foundation with public and private subnet architecture.
- VPC Flow Logs for network traffic visibility.
- CloudWatch Logs for flow log investigation.
- Investigation of network traffic records, including ACCEPT and REJECT actions.

**Secure private infrastructure access**
- Private EC2 access using AWS Systems Manager Session Manager.
- Private instance architecture without a public IP address.
- SSM interface endpoints.
- IAM instance profile and security group controls for private access.

**Python security automation**
- Python-based CloudTrail retrieval and event-processing exercises.
- Detection of selected sensitive AWS API activities.
- Reusable severity classification logic.
- Integrated sample-based detection, finding enrichment, and security reporting.
- Separation of detection, classification, and reporting into reusable Python modules.

The Python detection and reporting workflow currently uses sample CloudTrail-style events. Connecting that integrated workflow to live CloudTrail data is a next step.

## Start here

If you are new to the project, these are the best places to begin:

**Identity and authentication**

Explore how IAM, STS, and GitHub OIDC establish workload identity and temporary AWS access.

**Infrastructure and CI/CD**

See how Terraform and GitHub Actions are used to validate, plan, and deploy infrastructure through controlled workflows.
feature/python-cloudtrail-automation

**Network security**

Explore the VPC architecture, private subnet design, VPC Flow Logs, and network traffic investigation.

**Private infrastructure access**

See how AWS Systems Manager Session Manager provides access to private EC2 instances without requiring public IP addresses or inbound SSH access.



**Network security**

Explore the VPC architecture, private subnet design, VPC Flow Logs, and network traffic investigation.

**Private infrastructure access**

See how AWS Systems Manager Session Manager provides access to private EC2 instances without requiring public IP addresses or inbound SSH access.

**Python security automation**

Explore the development of reusable Python components for CloudTrail event detection, severity classification, finding enrichment, and reporting.

For implementation details and troubleshooting lessons, see the [documentation directory](./docs/README.md).

## How the pieces fit together

The lab connects source control, workload identity, infrastructure validation, and AWS deployment.

feature/python-cloudtrail-automation


Developer
    |
    v
Feature Branch
    |
    v
Pull Request
    |
    v
GitHub Actions
    |
    +---- GitHub OIDC
    |         |
    |         v
    |      AWS IAM Role
    |         |
    |         v
    |   Temporary STS Credentials
    |
    +---- Terraform CI
              |
              +---- Init
              +---- Format
              +---- Validate
              +---- Plan
              |
              v
        Amazon S3 Remote State
              |
              v
        AWS Infrastructure


Infrastructure deployment follows a separate controlled workflow, with a dedicated IAM role and protected deployment environment.

The security architecture also extends beyond deployment:

AWS Infrastructure
       |
       +---- IAM and Access Controls
       |
       +---- Network Security
       |         |
       |         v
       |    VPC Flow Logs
       |         |
       |         v
       |    CloudWatch Logs
       |
       +---- Private EC2 Access
       |         |
       |         v
       |    Systems Manager
       |
       +---- CloudTrail
                 |
                 v
          Python Automation
                 |
                 v
          Event Detection
                 |
                 v
          Severity Classification
                 |
                 v
          Security Reporting




The Python workflow is currently tested with sample event records; live CloudTrail integration remains future work.

This is the part of the project I find most valuable: the security controls are connected instead of treated as separate exercises.

## A closer look at the infrastructure

Terraform manages the AWS networking foundation, which has evolved from the initial public subnet into a more restrictive private infrastructure design.

The initial networking foundation includes:



The initial networking foundation includes:

VPC
 |
 +---- Public Subnet
 |       |
 |       +---- Route Table
 |       +---- Internet Gateway
 |       +---- Internet Route
 |
 +---- Private Subnet
         |
         +---- Private EC2
         |
         +---- SSM Interface Endpoints

The private EC2 access design uses Systems Manager Session Manager, allowing management access without assigning the instance a public IP address or opening inbound SSH access.

VPC Flow Logs and CloudWatch Logs provide additional visibility into network traffic for investigation.

## Secure CI/CD

One of the first major security decisions in the lab was avoiding long-lived AWS credentials in GitHub Actions.

The authentication flow is:

GitHub Actions
      |
      v
GitHub OIDC
      |
      v
AWS IAM OIDC Provider
      |
      v
Scoped IAM Role
      |
      v
STS Temporary Credentials
      |
      v
AWS APIs


The goal is simple: GitHub Actions receives temporary credentials for the work it is authorized to perform rather than relying on permanent AWS access keys.


The goal is simple: GitHub Actions receives temporary credentials for the work it is authorized to perform rather than relying on permanent AWS access keys.

This is also tied to the repository workflow:



This is also tied to the repository workflow:


Feature Branch
      |
      v
Pull Request
      |
      v
Automated Terraform Checks
      |
      v
Review and Approval
      |
      v
Squash Merge
      |
      v
Protected main
      |
      v
Controlled Deployment


Terraform validation and planning are separated from infrastructure deployment to establish clearer permission boundaries.

## Python security automation

The project is now expanding into Python-based AWS security automation.

The initial implementation focuses on selected sensitive CloudTrail-style events:

- `DeleteTrail`
- `StopLogging`
- `CreateAccessKey`

The workflow uses separate Python modules for detection, severity classification, and reporting.

Detected findings are enriched with severity information while preserving the original event records.

The next development stage is to connect the integrated workflow to real AWS CloudTrail events using Boto3, then expand detection and alerting capabilities.

See [Python Security Automation – AWS CloudTrail](./docs/python-security-automation.md).

## Why I am building this

I wanted a project that goes beyond learning individual AWS services or memorizing Terraform syntax.

The real goal is to understand how these areas work together:


Identity
   +
Infrastructure
   +
Security
   +
CI/CD
   +
Monitoring
   +
Automation
   +
Incident Response


Some of the most valuable moments in this project have actually been the failures: broken trust policies, credential issues, Terraform state problems, branch conflicts, and CI failures.

Each one has become part of the engineering and troubleshooting process.

## Technology stack

| Area | Technology |
|---|---|
| Cloud | AWS |
| Infrastructure as Code | Terraform |
| Identity and Authentication | IAM, STS, GitHub OIDC |
| CI/CD | GitHub Actions |
| Network Security | VPC, Subnets, Route Tables, Security Groups, VPC Flow Logs |
| Monitoring and Logging | CloudTrail, CloudWatch Logs |
| Private Access | AWS Systems Manager Session Manager |
| Automation | Python, Boto3, PowerShell |
| CLI | AWS CLI |
| Version Control | Git, GitHub |

## Repository structure

enterprise-security-lab/
|
+-- .github/
|   +-- workflows/
|       +-- aws-oidc-test.yml
|       +-- terraform.yml
|       +-- terraform-apply.yml
|
+-- terraform/
|   +-- main.tf
|   +-- variables.tf
|   +-- outputs.tf
|   +-- README.md
|
+-- python/
|   +-- cloudtrail/
|       +-- store_result.py
|       +-- reusable_classification_function.py
|       +-- security_report.py
|       +-- ...
|
+-- docs/
|   +-- README.md
|   +-- milestone-2-secure-terraform-cicd.md
|   +-- milestone-3-controlled-terraform-deployment.md
|   +-- milestone-4-network-security-foundation.md
|   +-- milestone-5-vpc-flow-logs-investigation.md
|   +-- milestone-6-secure-private-ec2-access.md
|   +-- python-security-automation.md
|   +-- ...
|
+-- README.md


The `docs/` directory contains milestone documentation, architecture explanations, troubleshooting notes, and implementation details.

## What's next

The roadmap is intentionally incremental. The focus is on extending and improving the existing environment rather than simply adding more AWS services.

### Python and security automation
- Connect the integrated detection workflow to live CloudTrail events using Boto3.
- Expand detection rules and event analysis.
- Implement severity-based filtering and reporting.
- Develop automated security alerting.
- Explore incident investigation and response automation.

### AWS security and monitoring
- Expand CloudTrail monitoring and investigation.
- Explore GuardDuty and Security Hub.
- Develop centralized security logging.
- Implement KMS encryption where appropriate.
- Continue refining least-privilege IAM permissions.

### Network security
- Refine private subnet architecture.
- Develop controlled egress.
- Review security group and Network ACL configurations.
- Expand VPC Flow Logs investigation and network visibility.

### CI/CD and infrastructure security
- Continue refining Terraform state access permissions.
- Improve controlled Terraform deployment.
- Strengthen environment protection and deployment approvals.
- Maintain separate permissions for validation and deployment.

## Follow the build

This project is intentionally being developed incrementally.

The idea is not to jump straight to a finished architecture. Each milestone is implemented, tested, documented, and then carried forward into the next one.

If you are interested in cloud security, AWS, Terraform, IAM, or secure CI/CD, feel free to explore the repository, open an Issue, start a Discussion, or share an approach you would take differently.

**Repository:** https://github.com/mess-yimam-sec/enterprise-security-lab