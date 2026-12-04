# Automated Cloud Infrastructure Provisioning

<p align="center">
  <img src="screenshots/application-preview.png"
       alt="Automated Cloud Provisioning Application"
       width="700">
</p>

An infrastructure automation project using **Terraform, AWS-compatible LocalStack, Python, and Ansible** to provision and manage simulated cloud infrastructure.

## Project Overview

This project demonstrates how infrastructure provisioning and configuration tasks can be automated using Infrastructure as Code (IaC) and automation tools.

Terraform provisions simulated AWS infrastructure through LocalStack. Python extracts infrastructure outputs and generates a JSON configuration file. Ansible reads this configuration, generates a deployment report, and copies an HTML application into a local deployment directory.

## Technologies Used

- **Terraform:** Infrastructure as Code and resource provisioning
- **AWS / LocalStack:** AWS-compatible local cloud simulation
- **Python:** Infrastructure output processing and configuration generation
- **Ansible:** Configuration automation and local application file deployment
- **Git & GitHub:** Version control and project management

## Architecture and Workflow

1. Terraform provisions a simulated VPC, public subnet, internet gateway, route table, security group, and EC2 instance in LocalStack.
2. Terraform outputs infrastructure resource IDs and instance status.
3. Python reads Terraform outputs in JSON format.
4. Python generates an infrastructure configuration file.
5. Ansible reads the generated configuration.
6. Ansible creates a deployment report and copies the HTML application into a local deployment directory.
7. Python's built-in HTTP server serves the application locally.

## Project Structure

```text
automated-cloud-provisioning/
│
├── terraform/
│   ├── provider.tf
│   ├── main.tf
│   ├── ec2.tf
│   ├── variables.tf
│   ├── outputs.tf
│   └── .terraform.lock.hcl
│
├── python/
│   └── generate_config.py
│
├── ansible/
│   └── configure_infrastructure.yml
│
├── app/
│   └── index.html
│
└── .gitignore
```

Generated configuration, Terraform state, and local deployment files are excluded from version control.

## Prerequisites

- Windows with WSL2 and Ubuntu
- Docker Desktop
- LocalStack CLI
- Terraform
- Python 3
- Ansible
- Git

## Running the Project

### 1. Start LocalStack

Start LocalStack using the LocalStack CLI and verify that its services are available.

### 2. Provision Infrastructure

From the project directory, initialize and apply the Terraform configuration through LocalStack:

```bash
cd terraform
lstk terraform init
lstk terraform apply
```

Review the Terraform plan and approve the apply operation.

### 3. Generate Infrastructure Configuration

Run the Python automation script from the `python` directory:

```bash
cd ../python
python generate_config.py
```

This generates `infrastructure_config.json` containing infrastructure resource IDs and instance status.

### 4. Run Ansible Automation

From the project root:

```bash
ansible-playbook ansible/configure_infrastructure.yml
```

Ansible generates a deployment report and copies the HTML application into the deployment directory.

### 5. Run the Application Locally

```bash
cd deployment
python3 -m http.server 8000
```

Open the following URL in your browser:

```text
http://localhost:8000
```

## Key Features

- Infrastructure provisioning using Terraform
- AWS-compatible infrastructure simulation with LocalStack
- Automated extraction of Terraform outputs using Python
- Configuration and file deployment using Ansible
- Automated deployment report generation
- Local HTML application hosting

## Important Note

This project uses **LocalStack for local AWS service simulation**. It does not provision resources in a live AWS account.

The EC2 instance is simulated by LocalStack. Ansible runs locally and manages configuration files and application deployment on the local machine. The HTML application is served using Python's local HTTP server, not hosted on the simulated EC2 instance.

## Learning Outcomes

- Understanding Infrastructure as Code
- Working with Terraform resources and outputs
- Automating infrastructure workflows using Python
- Using Ansible for configuration automation
- Understanding AWS infrastructure components
- Integrating multiple DevOps tools in one project
