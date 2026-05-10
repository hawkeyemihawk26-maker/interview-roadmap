import json
import os

new_questions = [
    {
        "id": "devops-61",
        "question": "What is Infrastructure as Code (IaC)?",
        "answer": "**Infrastructure as Code (IaC)** is the managing and provisioning of infrastructure through code instead of through manual processes.\\n\\n### Key Benefits\\n- **Consistency**: Eliminates manual configuration errors and 'snowflake' servers.\\n- **Speed**: Allows you to spin up environments quickly.\\n- **Version Control**: Infrastructure changes can be tracked, reviewed, and rolled back using Git.\\n- **Documentation**: The code itself serves as the documentation of your infrastructure.\\n\\n### Diagram\\n```mermaid\\ngraph LR\\n    Code[IaC Code: Terraform/Ansible] -->|API Calls| Cloud[AWS / GCP / Azure]\\n    Cloud -->|Creates| Resources[VMs, Networks, DBs]\\n    style Code fill:#6366f1,color:#fff\\n```",
        "difficulty": "Easy",
        "tags": ["IaC", "Concepts"]
    },
    {
        "id": "devops-62",
        "question": "Declarative vs Imperative IaC.",
        "answer": "These are two different approaches to defining infrastructure in code.\\n\\n### Declarative (What)\\n- **Concept**: You define the **desired state** of the infrastructure, and the tool figures out how to achieve it.\\n- **Example**: 'I want 3 EC2 instances.' If you already have 1, the tool creates 2 more.\\n- **Tools**: Terraform, CloudFormation, Kubernetes manifests.\\n\\n### Imperative (How)\\n- **Concept**: You define the **specific steps** to be taken to achieve the desired state.\\n- **Example**: 'Step 1: Create an instance. Step 2: Install nginx. Step 3: Configure firewall.'\\n- **Tools**: Ansible, Chef, Puppet, shell scripts.\\n\\n### Diagram\\n```mermaid\\ngraph TD\\n    subgraph Declarative\\n        D[State: 3 VMs] --> DT[Terraform] -->|Ensures| DR[3 VMs exist]\\n    end\\n    subgraph Imperative\\n        I[Script: Add 1 VM] --> IT[Ansible] -->|Executes| IR[Adds 1 VM]\\n    end\\n```",
        "difficulty": "Medium",
        "tags": ["IaC", "Concepts"]
    },
    {
        "id": "devops-63",
        "question": "What is Terraform and how does it work?",
        "answer": "**Terraform** is an open-source infrastructure as code software tool created by HashiCorp. It allows users to define and provision a datacenter infrastructure using a declarative configuration language known as HashiCorp Configuration Language (HCL).\\n\\n### How it Works\\n1. **Write**: You write HCL code defining your infrastructure (e.g., `main.tf`).\\n2. **Plan**: Run `terraform plan` to see what changes Terraform will make to match your code.\\n3. **Apply**: Run `terraform apply` to execute the changes.\\n\\n### Core Components\\n- **Executable**: The CLI tool.\\n- **Config files**: `.tf` files containing HCL.\\n- **State file**: `terraform.tfstate` tracking the current state.\\n\\n### Diagram\\n```mermaid\\ngraph LR\\n    Code[HCL Code] -->|Plan/Apply| TF[Terraform CLI]\\n    TF -->|Reads/Updates| State[(State File)]\\n    TF -->|Provisions| Cloud[Cloud Provider]\\n    style TF fill:#6366f1,color:#fff\\n```",
        "difficulty": "Medium",
        "tags": ["IaC", "Terraform"]
    },
    {
        "id": "devops-64",
        "question": "Why is the Terraform State file important and how do you secure it?",
        "answer": "The **Terraform State file** (`terraform.tfstate`) is a JSON file that maps your configuration to real-world resources. It is the single source of truth for Terraform.\\n\\n### Importance\\n- **Mapping**: It knows which real resource maps to which block in your code.\\n- **Performance**: It caches resource attributes to speed up planning.\\n- **Dependency Tracking**: It tracks dependencies between resources.\\n\\n### How to Secure It\\n1. **Remote Backend**: Store it in a remote backend like AWS S3, Azure Blob Storage, or Terraform Cloud, not on your local machine.\\n2. **Encryption**: Enable encryption at rest on the storage bucket.\\n3. **State Locking**: Use a locking mechanism (like DynamoDB with S3) to prevent concurrent writes that could corrupt the file.\\n4. **Access Control**: Restrict who can read/write to the state storage.\\n\\n### Diagram\\n```mermaid\\ngraph LR\\n    TF[Terraform CLI] -->|Locks & Reads| S3[(S3 Bucket: State)]\\n    TF -->|Locks| DB[(DynamoDB: Lock)]\\n    style S3 fill:#10b981,color:#fff\\n    style DB fill:#ef4444,color:#fff\\n```",
        "difficulty": "Hard",
        "tags": ["IaC", "Terraform", "Security"]
    },
    {
        "id": "devops-65",
        "question": "What is a 'Provider' in Terraform?",
        "answer": "A **Provider** in Terraform is a plugin that Terraform uses to translate the API interactions with a specific service. Providers understand API interactions and expose resources.\\n\\n### How it works\\nTerraform itself is generic. To interact with AWS, it needs the `aws` provider. To interact with Kubernetes, it needs the `kubernetes` provider.\\n\\n### Examples\\n- **Cloud**: `aws`, `google`, `azurerm`.\\n- **SaaS**: `cloudflare`, `github`.\\n- **Local**: `local` (for managing local files).\\n\\n### Diagram\\n```mermaid\\ngraph LR\\n    TF[Terraform Core] -->|Uses| P1[AWS Provider] -->|Calls API| AWS[AWS Cloud]\\n    TF -->|Uses| P2[K8s Provider] -->|Calls API| K8s[Kubernetes]\\n    style TF fill:#6366f1,color:#fff\\n```",
        "difficulty": "Easy",
        "tags": ["IaC", "Terraform"]
    },
    {
        "id": "devops-66",
        "question": "What is a 'Module' in Terraform?",
        "answer": "A **Module** is a container for multiple resources that are used together. Modules are used to create reusable abstractions, so you can write code once and use it many times.\\n\\n### Benefits\\n- **Reusability**: Define a standard VPC or Web Server setup once and reuse it across projects.\\n- **Organization**: Break down large configurations into smaller, manageable files.\\n- **Encapsulation**: Hide complexity from the user of the module.\\n\\n### Types\\n- **Root Module**: The main configuration directory where you run `terraform apply`.\\n- **Child Module**: A module called by the root module.\\n\\n### Diagram\\n```mermaid\\ngraph TD\\n    Root[Root Module] -->|Calls| M1[VPC Module]\\n    Root -->|Calls| M2[App Module]\\n    M1 -->|Creates| VPC[VPC + Subnets]\\n    M2 -->|Creates| EC2[EC2 Instances]\\n    style Root fill:#333,color:#fff\\n```",
        "difficulty": "Medium",
        "tags": ["IaC", "Terraform"]
    },
    {
        "id": "devops-67",
        "question": "Terraform vs Ansible (When to use which?).",
        "answer": "While both are IaC tools, they excel at different tasks. They are often used together.\\n\\n### Terraform (Provisioning)\\n- **Strength**: Orchestrating the creation of infrastructure (VMs, Networks, Databases).\\n- **Type**: Declarative.\\n- **Use Case**: 'I need 5 servers and a load balancer.'\\n\\n### Ansible (Configuration Management)\\n- **Strength**: Configuring software on existing servers.\\n- **Type**: Imperative (but can be declarative in playbooks).\\n- **Use Case**: 'Install Nginx and copy this config file to all 5 servers.'\\n\\n### The Golden Combo\\nUse **Terraform** to create the infrastructure, and then use **Ansible** to configure it.\\n\\n### Diagram\\n```mermaid\\ngraph LR\\n    TF[Terraform] -->|1. Creates| VM[Raw VM]\\n    Ansible[Ansible] -->|2. Configures| VM\\n    VM -->|Result| App[Web Server]\\n    style TF fill:#6366f1,color:#fff\\n    style Ansible fill:#ef4444,color:#fff\\n```",
        "difficulty": "Medium",
        "tags": ["IaC", "Terraform", "Ansible"]
    },
    {
        "id": "devops-68",
        "question": "What is Ansible and how does it work? (Push vs Pull).",
        "answer": "**Ansible** is an open-source IT automation engine that automates cloud provisioning, configuration management, application deployment, and intra-service orchestration.\\n\\n### How it Works (Push Model)\\nAnsible is **agentless**. You don't need to install anything on the target nodes. It connects via **SSH** (or WinRM for Windows), pushes small programs called 'Ansible modules' to the nodes, executes them, and removes them.\\n\\n### Push vs Pull\\n- **Push (Ansible)**: The control machine connects to the nodes and pushes configurations. Easier to set up, no agent required.\\n- **Pull (Chef/Puppet)**: Nodes check in with a central server and pull their configurations. Better for auto-scaling environments.\\n\\n### Diagram\\n```mermaid\\ngraph LR\\n    Control[Control Node] -->|SSH: Push| N1[Node 1]\\n    Control -->|SSH: Push| N2[Node 2]\\n    Control -->|SSH: Push| N3[Node 3]\\n    style Control fill:#ef4444,color:#fff\\n```",
        "difficulty": "Medium",
        "tags": ["IaC", "Ansible"]
    },
    {
        "id": "devops-69",
        "question": "What is an Ansible Playbook?",
        "answer": "An **Ansible Playbook** is a blueprint of automation tasks, which are complex IT actions executed with limited or no human involvement. They are written in **YAML**.\\n\\n### Components\\n- **Hosts**: The target machines to run the tasks on.\\n- **Tasks**: The actions to take (e.g., install a package, start a service).\\n- **Handlers**: Tasks that run only when notified by another task (e.g., restart service after config change).\\n\\n### Example\\n```yaml\\n- hosts: webservers\\n  tasks:\\n    - name: Ensure Apache is installed\\n      apt:\\n        name: apache2\\n        state: present\\n```\\n\\n### Diagram\\n```mermaid\\ngraph TD\\n    PB[Playbook.yml] -->|Defines| Tasks[Tasks]\\n    Tasks -->|1| T1[Install Nginx]\\n    Tasks -->|2| T2[Copy Config]\\n    Tasks -->|3| T3[Start Service]\\n    style PB fill:#ef4444,color:#fff\\n```",
        "difficulty": "Easy",
        "tags": ["IaC", "Ansible"]
    },
    {
        "id": "devops-70",
        "question": "What is 'Idempotency' in IaC?",
        "answer": "**Idempotency** is the property of certain operations in mathematics and computer science whereby they can be applied multiple times without changing the result beyond the initial application.\\n\\n### In IaC Context\\nIt means that running your IaC code once has the same effect as running it 10 times. The tool checks the current state and only applies changes if the actual state differs from the desired state.\\n\\n### Why is it important?\\n- **Safety**: You can run the code safely without worrying about breaking things or creating duplicate resources.\\n- **Predictability**: You always know what the state will be after execution.\\n\\n### Diagram\\n```mermaid\\ngraph LR\\n    Run1[Run 1] -->|Creates| VM[1 VM]\\n    Run2[Run 2] -->|Checks| VM\\n    Run2 -->|Result| NoChange[No Change]\\n    style Run2 fill:#10b981,color:#fff\\n```",
        "difficulty": "Medium",
        "tags": ["IaC", "Concepts"]
    },
    {
        "id": "devops-71",
        "question": "What is AWS CloudFormation?",
        "answer": "**AWS CloudFormation** is a service that helps you model and set up your AWS resources so that you can spend less time managing those resources and more time focusing on your applications.\\n\\n### Key Features\\n- **JSON/YAML**: Templates are written in JSON or YAML.\\n- **AWS Only**: Native to AWS, supports almost all AWS resources.\\n- **Stacks**: Resources are managed as a single unit called a 'Stack'.\\n\\n### CloudFormation vs Terraform\\n- **Scope**: CloudFormation is AWS-only; Terraform is multi-cloud.\\n- **State**: CloudFormation manages state internally; Terraform requires you to manage the state file.\\n\\n### Diagram\\n```mermaid\\ngraph LR\\n    Template[YAML Template] -->|Upload| CF[CloudFormation]\\n    CF -->|Creates| Stack[Stack: EC2, RDS, S3]\\n    style CF fill:#f59e0b,color:#fff\\n```",
        "difficulty": "Medium",
        "tags": ["IaC", "AWS"]
    },
    {
        "id": "devops-72",
        "question": "What is Pulumi and how does it differ from Terraform?",
        "answer": "**Pulumi** is an open-source infrastructure as code tool that allows you to use familiar programming languages to create, deploy, and manage cloud infrastructure.\\n\\n### Key Difference\\n- **Terraform**: Uses a domain-specific language (HCL).\\n- **Pulumi**: Uses real programming languages like **TypeScript, Python, Go, and C#**.\\n\\n### Why use Pulumi?\\n- **Power of Programming Languages**: Use loops, conditionals, functions, and standard package managers.\\n- **Better Testing**: Use standard unit testing frameworks.\\n- **No new language to learn**: Use the language you already know.\\n\\n### Diagram\\n```mermaid\\ngraph LR\\n    Code[Python/TS Code] -->|pulumi up| Pulumi[Pulumi Engine]\\n    Pulumi -->|Provisions| Cloud[Cloud Provider]\\n    style Code fill:#10b981,color:#fff\\n```",
        "difficulty": "Medium",
        "tags": ["IaC", "Tools"]
    },
    {
        "id": "devops-73",
        "question": "How do you handle drift in IaC?",
        "answer": "**Configuration Drift** occurs when the actual state of your infrastructure becomes different from the desired state defined in your IaC code (usually due to manual changes).\\n\\n### How to Handle It\\n1. **Detection**: Run `terraform plan`. It will compare the real state with the code and show the differences (drift).\\n2. **Correction (Override)**: Run `terraform apply` to overwrite manual changes and restore the state defined in code.\\n3. **Correction (Import)**: If the manual change was intentional, update the code to match the new reality and use `terraform import` or update state.\\n4. **Prevention**: Restrict manual access to the cloud console (Read-only access for humans).\\n\\n### Diagram\\n```mermaid\\ngraph TD\\n    Code[Code: 2 VMs] -->|Sync| Real[Real: 2 VMs]\\n    Human[Human] -->|Manually Adds| Real\\n    Real -->|Now| Drift[Real: 3 VMs]\\n    TF[Terraform Plan] -->|Detects| Drift\\n```",
        "difficulty": "Hard",
        "tags": ["IaC", "Terraform", "Best Practices"]
    },
    {
        "id": "devops-74",
        "question": "What is 'Immutable Infrastructure'?",
        "answer": "**Immutable Infrastructure** is an approach to managing software deployments in which servers are never modified after they are deployed. If a change is needed, a new server is built from a common base image with the change, and the old server is destroyed.\\n\\n### Mutable (Old way)\\n- You log into a server and update a config file or package.\\n- Leads to 'configuration drift'.\\n\\n### Immutable (New way)\\n- You never log into a server.\\n- To update, you build a new machine image (AMI), deploy it, and terminate the old one.\\n\\n### Benefits\\n- **Consistency**: Guaranteed state.\\n- **Easy Rollbacks**: Just switch traffic back to the old servers.\\n\\n### Diagram\\n```mermaid\\ngraph LR\\n    subgraph Mutable\\n        V1[VM v1] -->|Update in place| V1_new[VM v1.1]\\n    end\\n    subgraph Immutable\\n        V2[VM v1] -->|Destroy| Dead[X]\\n        Build[Build Image] --> V3[VM v2]\\n    end\\n    style Immutable fill:#e0f2fe,stroke:#0369a1\\n```",
        "difficulty": "Hard",
        "tags": ["IaC", "Concepts"]
    },
    {
        "id": "devops-75",
        "question": "Infrastructure as a Service (IaaS) vs PaaS vs SaaS.",
        "answer": "These are the three main types of cloud computing services.\\n\\n### 1. IaaS (Infrastructure as a Service)\\n- **What you get**: Raw compute, storage, and networking.\\n- **Your responsibility**: OS, middleware, runtime, data, applications.\\n- **Examples**: AWS EC2, Google Compute Engine.\\n\\n### 2. PaaS (Platform as a Service)\\n- **What you get**: A platform allowing customers to develop, run, and manage applications without the complexity of building infrastructure.\\n- **Your responsibility**: Applications and data.\\n- **Examples**: Heroku, AWS Elastic Beanstalk, Google App Engine.\\n\\n### 3. SaaS (Software as a Service)\\n- **What you get**: A complete software product run and managed by the service provider.\\n- **Your responsibility**: Only using the software.\\n- **Examples**: Gmail, Salesforce, Microsoft 365.\\n\\n### Diagram\\n```mermaid\\ngraph TD\\n    subgraph Managed by You\\n        I[IaaS: App, Data, OS] --- P[PaaS: App, Data] --- S[SaaS: None]\\n    end\\n    style I fill:#ef4444,color:#fff\\n    style P fill:#f59e0b,color:#fff\\n    style S fill:#10b981,color:#fff\\n```",
        "difficulty": "Easy",
        "tags": ["IaC", "Cloud Concepts"]
    },
    {
        "id": "devops-76",
        "question": "How do you test IaC code?",
        "answer": "Testing infrastructure code is harder than testing application code because it usually requires interacting with real cloud APIs.\\n\\n### Types of Tests\\n1. **Static Analysis (Linting)**: Checks for syntax and style without executing. (e.g., `tflint`, `ansible-lint`).\\n2. **Security Scanning**: Checks for security misconfigurations (e.g., `tfsec`, `checkov`).\\n3. **Integration Testing**: Actually creates the resources in a sandbox environment, verifies them, and destroys them. (e.g., **Terratest** using Go).\\n\\n### Diagram\\n```mermaid\\ngraph LR\\n    Code[Terraform Code] --> Lint[Static Lint]\\n    Lint -->|Pass| Sec[Security Scan]\\n    Sec -->|Pass| TT[Terratest: Create & Verify]\\n    TT -->|Pass| Done[Ready]\\n    style TT fill:#ef4444,color:#fff\\n```",
        "difficulty": "Hard",
        "tags": ["IaC", "Testing"]
    },
    {
        "id": "devops-77",
        "question": "What is 'Packer' and why is it used?",
        "answer": "**Packer** is an open-source tool created by HashiCorp for creating identical machine images for multiple platforms from a single source configuration.\\n\\n### Why use it?\\n- **Pre-baked Images**: Instead of installing software on boot (slow), you pre-bake the software into the image (fast boot).\\n- **Multi-Cloud**: Create an AWS AMI, a GCP image, and a Docker image all from the same configuration file.\\n\\n### Workflow with Terraform\\n1. Use **Packer** to build a machine image with Nginx installed.\\n2. Use **Terraform** to provision servers using that image.\\n\\n### Diagram\\n```mermaid\\ngraph LR\\n    Config[Config File] --> Packer[Packer] -->|Builds| AMI[AWS AMI]\\n    Packer -->|Builds| GCI[GCP Image]\\n    style Packer fill:#6366f1,color:#fff\\n```",
        "difficulty": "Medium",
        "tags": ["IaC", "Tools"]
    },
    {
        "id": "devops-78",
        "question": "How do you manage secrets in IaC?",
        "answer": "Similar to CI/CD, managing secrets in IaC requires careful handling to avoid exposing sensitive data.\\n\\n### Techniques\\n1. **Environment Variables**: Pass secrets to Terraform as environment variables (`TF_VAR_db_password`).\\n2. **Variable Files (Ignored)**: Store secrets in a `secret.tfvars` file and add it to `.gitignore`.\\n3. **Encrypted Files**: Use tools like **Ansible Vault** or **git-crypt** to encrypt secret files in the repository.\\n4. **Dynamic Fetching**: Use Terraform data sources to fetch secrets from AWS Secrets Manager or Vault at runtime.\\n\\n### Warning\\nTerraform state files store secrets in **plain text**. This is why securing the state file is critical!\\n\\n### Diagram\\n```mermaid\\ngraph LR\\n    TF[Terraform] -->|Fetches| AWS[AWS Secrets Manager]\\n    AWS -->|Returns| Pass[Password]\\n    TF -->|Uses to create| DB[Database]\\n    style AWS fill:#ef4444,color:#fff\\n```",
        "difficulty": "Hard",
        "tags": ["IaC", "Security"]
    },
    {
        "id": "devops-79",
        "question": "What is a 'Resource' in Terraform?",
        "answer": "**Resources** are the most important element in the Terraform language. Each resource block describes one or more infrastructure objects, such as a virtual network, compute instance, or higher-level component such as a DNS record.\\n\\n### Syntax\\n```hcl\\nresource 'aws_instance' 'web' {\\n  ami           = 'ami-a1b2c3d4'\\n  instance_type = 't2.micro'\\n}\\n```\\n- `aws_instance`: Resource Type (defined by the provider).\\n- `web`: Resource Name (used locally to reference this resource).\\n\\n### Diagram\\n```mermaid\\ngraph LR\\n    Block[Resource Block] -->|Maps to| Object[Real Cloud Object]\\n    style Block fill:#6366f1,color:#fff\\n```",
        "difficulty": "Easy",
        "tags": ["IaC", "Terraform"]
    },
    {
        "id": "devops-80",
        "question": "Explain 'Remote State' in Terraform.",
        "answer": "By default, Terraform stores state locally in a file named `terraform.tfstate`. **Remote State** is a feature that allows Terraform to write the state data to a remote data store.\\n\\n### Why use Remote State?\\n- **Team Collaboration**: Multiple people can work on the same infrastructure without overwriting each other's changes.\\n- **Security**: State files often contain sensitive data; remote stores can be encrypted.\\n- **State Locking**: Prevents concurrent modifications.\\n\\n### Common Backends\\nAmazon S3 (with DynamoDB for locking), Azure Blob Storage, Terraform Cloud, Consul.\\n\\n### Diagram\\n```mermaid\\ngraph LR\\n    Dev1[Dev 1] -->|terraform apply| Remote[(Remote S3 Bucket)]\\n    Dev2[Dev 2] -->|terraform apply| Remote\\n    Remote -->|Locks| Lock[(DynamoDB)]\\n    style Remote fill:#10b981,color:#fff\\n```",
        "difficulty": "Medium",
        "tags": ["IaC", "Terraform"]
    }
]

file_path = "c:\\projects\\roadmap\\scratch\\devops_100_real.json"

if os.path.exists(file_path):
    with open(file_path, "r") as f:
        data = json.load(f)
else:
    data = []

data.extend(new_questions)

with open(file_path, "w") as f:
    json.dump(data, f, indent=2)

print(f"Appended {len(new_questions)} questions.")
