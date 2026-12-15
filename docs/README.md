# Enterprise Security Lab — Documentation

This folder contains the technical documentation behind my Enterprise Security Lab.

I am building the lab step by step rather than as a collection of isolated AWS exercises. As I add new controls, I document what I built, why I made certain security decisions, problems I ran into, and what I learned while troubleshooting them.

If you are looking for the overall project and current status, start with the [main project README](../README.md).

---

## Identity and Authentication

Identity was one of the first areas I worked through because the rest of the lab depends on having a secure way for users, tools, and workloads to access AWS.

This part of the project covers IAM, MFA, STS, role assumption, temporary credentials, and GitHub OIDC federation.

### Documentation

- [GitHub OIDC → AWS Federation](./github-oidc-aws-federation.md)
- [IAM Authentication Troubleshooting](./iam-authentication-troubleshooting.md)
- [Identity and Authentication Runbook](./enterprise-security-lab-identity-authentication-runbook.md)

One of the main lessons from this work was learning to separate **authentication, authorization, and trust**.

For example, giving an IAM role permissions is not enough by itself. The trust relationship also has to define who is allowed to assume that role.

That became especially important when GitHub Actions began authenticating to AWS through OIDC.

## Terraform and CI/CD

After establishing the identity foundation, I started managing the AWS environment with Terraform and building a controlled GitHub workflow around infrastructure changes.

Instead of treating Terraform as something I only run from my laptop, the project uses a workflow where infrastructure changes are reviewed and validated before deployment.

The workflow includes:

Instead of treating Terraform as something I only run from my laptop, the project uses a workflow where infrastructure changes are reviewed and validated before deployment.

The workflow includes:

Feature Branch
      |
      v
Pull Request
      |
      v
Terraform Validation / Plan
      |
      v
Review
      |
      v
Protected main
      |
      v
Deployment Approval
      |
      v
Terraform Apply

GitHub Actions authenticates to AWS using OIDC and receives temporary credentials through AWS STS rather than relying on long-lived AWS access keys stored in GitHub.

### Documentation

- [Terraform CI/CD Validation](./terraform-cicd-validation.md)
- [Terraform Infrastructure and Configuration](../terraform/README.md)

## Infrastructure as Code

Terraform is used to build and manage the AWS infrastructure for the lab.

The networking foundation has expanded beyond the initial public subnet to include private infrastructure.

The architecture includes:

VPC
 |
 +---- Public Subnet
 |       |
 |       +---- Route Table
 |       +---- Route Table Association
 |       +---- Internet Gateway
 |       +---- Internet Route
 |
 +---- Private Subnet
         |
         +---- Private EC2
         |
         +---- SSM Interface Endpoints


The lab also uses VPC Flow Logs and CloudWatch Logs to provide visibility into network traffic and support investigation.

Terraform state is stored remotely in Amazon S3 rather than being committed to the repository. The state configuration uses S3 versioning and public-access protection.

=======

The networking foundation has expanded beyond the initial public subnet to include private infrastructure.

The architecture includes:

```text
VPC
 |
 +---- Public Subnet
 |       |
 |       +---- Route Table
 |       +---- Route Table Association
 |       +---- Internet Gateway
 |       +---- Internet Route
 |
 +---- Private Subnet
         |
         +---- Private EC2
         |
         +---- SSM Interface Endpoints

The lab also uses VPC Flow Logs and CloudWatch Logs to provide visibility into network traffic and support investigation.

Terraform state is stored remotely in Amazon S3 rather than being committed to the repository. The state configuration uses S3 versioning and public-access protection.

## Secure Terraform Deployment

The Terraform deployment process is separated from the validation and planning process.

The CI workflow can inspect and plan infrastructure changes, while the Apply workflow uses a dedicated deployment role:

`EnterpriseSecurityLab-TerraformDeploy`

The deployment path looks like this:

GitHub Actions
      |
      v
GitHub OIDC
      |
      v
AWS STS
      |
      v
Temporary Credentials
      |
      v
Terraform Deployment Role
      |
      v
Terraform Apply
      |
      v
AWS Infrastructure
```

The Apply workflow also uses the protected `terraform-deploy` GitHub environment so that deployment requires approval before Terraform is allowed to make infrastructure changes.

This was an important step in moving the project from simply running Terraform in CI to building a controlled deployment process.

---

## Network Security and Monitoring

As the infrastructure developed, the project expanded into network security and visibility.

This stage introduced VPC Flow Logs and CloudWatch Logs to support investigation of network traffic.

The investigation exercises included:

- Reviewing VPC Flow Log records.
- Understanding ACCEPT and REJECT traffic actions.
- Using CloudWatch Logs to inspect network activity.
- Connecting network visibility to the broader security monitoring objectives of the lab.

The goal is to understand how network-level evidence can support security investigation and troubleshooting.

## Secure Private EC2 Access

The lab also introduced private EC2 access through AWS Systems Manager Session Manager.

The design focuses on managing private infrastructure without exposing instances directly to the public internet.

The implementation includes:

- A private EC2 instance without a public IP address.
- Systems Manager Session Manager for administrative access.
- SSM interface VPC endpoints.
- An IAM instance profile for the EC2 instance.
- Security group controls supporting communication with the SSM endpoints.

This stage demonstrates how private infrastructure can be managed without depending on inbound SSH access.

The Apply workflow also uses the protected `terraform-deploy` GitHub environment so that deployment requires approval before Terraform is allowed to make infrastructure changes.

This was an important step in moving the project from simply running Terraform in CI to building a controlled deployment process.


## Network Security and Monitoring

As the infrastructure developed, the project expanded into network security and visibility.

This stage introduced VPC Flow Logs and CloudWatch Logs to support investigation of network traffic.

The investigation exercises included:

- Reviewing VPC Flow Log records.
- Understanding ACCEPT and REJECT traffic actions.
- Using CloudWatch Logs to inspect network activity.
- Connecting network visibility to the broader security monitoring objectives of the lab.

The goal is to understand how network-level evidence can support security investigation and troubleshooting.

---

## Secure Private EC2 Access

The lab also introduced private EC2 access through AWS Systems Manager Session Manager.

The design focuses on managing private infrastructure without exposing instances directly to the public internet.

The implementation includes:

- A private EC2 instance without a public IP address.
- Systems Manager Session Manager for administrative access.
- SSM interface VPC endpoints.
- An IAM instance profile for the EC2 instance.
- Security group controls supporting communication with the SSM endpoints.

This stage demonstrates how private infrastructure can be managed without depending on inbound SSH access.

## Python Security Automation

The project is expanding into Python-based AWS security automation, with an initial focus on CloudTrail event detection and reporting.

The current sample-based workflow includes:

- Detection of selected sensitive AWS API activities:
  - `DeleteTrail`
  - `StopLogging`
  - `CreateAccessKey`
- Reusable severity classification logic.
- Enrichment of detected findings with severity information.
- Structured security investigation reporting.
- Separate Python modules for detection, classification, and reporting.

The integrated workflow has been tested using sample CloudTrail-style event records.

The next step is to connect the integrated detection and reporting workflow to live CloudTrail events using Boto3.

### Documentation

- [Python Security Automation — AWS CloudTrail](./python-security-automation.md)

## Troubleshooting and Lessons Learned

I am intentionally keeping troubleshooting documentation as part of this repository.

A large part of the learning has come from things that did not work the first time.

Some of the issues I have worked through include:

- AWS CLI authentication and expired sessions.
- IAM permissions and role assumption.
- MFA and temporary credentials.
- GitHub OIDC trust-policy failures.
- OIDC subject and audience claims.
- Terraform remote-state configuration.
- Git branch divergence after squash merges.
- Protected branch behavior.
- GitHub Actions YAML indentation and configuration errors.
- Separating Terraform Plan permissions from Apply permissions.
- Network traffic investigation and interpretation.
- Private EC2 access and Systems Manager configuration.
- Python module imports, function integration, and event processing.

I do not want this repository to show only the final working configuration. Understanding why something failed and how I verified the fix is part of the project.

---

## Project Milestones

The milestone documents are shorter summaries of major stages of the lab.

They are intended to show how the project is progressing without requiring someone to read every troubleshooting or implementation document.

### Milestone 2 — Secure Terraform CI/CD

Established the Terraform CI foundation, bringing together GitHub Actions, AWS OIDC authentication, Terraform validation and planning, remote state, pull requests, and protected branch controls.

[Read Milestone 2 — Secure Terraform CI/CD](./milestone-2-secure-terraform-cicd.md)

### Milestone 3 — Controlled Terraform Deployment

Extended the CI foundation into controlled infrastructure deployment. Introduced a separate Terraform deployment role, AWS STS temporary credentials, a protected GitHub deployment environment, approval before deployment, and automated Terraform Apply.

[Read Milestone 3 — Controlled Terraform Deployment](./milestone-3-controlled-terraform-deployment.md)

### Milestone 4 — Network Security Foundation

Expanded the AWS networking architecture and introduced additional network security controls as the foundation for private infrastructure and network visibility.

[Read Milestone 4 — Network Security Foundation](./milestone-4-network-security-foundation.md)

### Milestone 5 — VPC Flow Logs and Network Traffic Investigation

Introduced VPC Flow Logs and CloudWatch Logs to investigate network traffic and understand how ACCEPT and REJECT records can support network security analysis.

[Read Milestone 5 — VPC Flow Logs Investigation](./milestone-5-vpc-flow-logs-investigation.md)

### Milestone 6 — Secure Private EC2 Access

Implemented private EC2 access using AWS Systems Manager Session Manager, SSM interface endpoints, and IAM instance permissions without requiring a public IP address or inbound SSH access.

[Read Milestone 6 — Secure Private EC2 Access](./milestone-6-secure-private-ec2-access.md)

### Python Security Automation — AWS CloudTrail

Developed and tested a sample-based Python workflow for sensitive event detection, severity classification, finding enrichment, and security reporting.

[Read Python Security Automation — AWS CloudTrail](./python-security-automation.md)

---

## Where I Am Going Next

The next phase of the lab focuses on extending the existing architecture and improving its security automation capabilities.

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

As each major stage is completed, I will add or update its documentation and link it here.

## Navigation

- [← Enterprise Security Lab](../README.md)
- [Terraform Infrastructure](../terraform/README.md)
- [Milestone 2 — Secure Terraform CI/CD](./milestone-2-secure-terraform-cicd.md)
- [Milestone 3 — Controlled Terraform Deployment](./milestone-3-controlled-terraform-deployment.md)
- [Read Milestone 4 — Network Security and Flow Logs](./milestone-4-network-security-and-flow-logs.md)
- [Milestone 5 — VPC Flow Logs Investigation](./milestone-5-vpc-flow-logs-investigation.md)
- [Milestone 6 — Secure Private EC2 Access](./milestone-6-secure-private-ec2-access.md)
- [Python Security Automation — AWS CloudTrail](./python-security-automation.md)
