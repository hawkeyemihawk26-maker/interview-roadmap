import json
import os

new_questions = [
    {
        "id": "devops-41",
        "question": "What is CI/CD and why is it important?",
        "answer": "**CI/CD** stands for Continuous Integration and Continuous Delivery (or Deployment). It is a method to frequently deliver apps to customers by introducing automation into the stages of app development.\\n\\n### 1. Continuous Integration (CI)\\nDevelopers frequently merge their code changes into a central repository. Automated builds and tests are run to ensure the code is valid and doesn't break existing functionality.\\n\\n### 2. Continuous Delivery (CD)\\nAutomatically prepares the code for a release to production. It ensures that the code is always in a deployable state.\\n\\n### 3. Continuous Deployment (CD)\\nGoes a step further than Continuous Delivery. Every change that passes all stages of your production pipeline is released to your customers automatically.\\n\\n### Why it's Important\\n- **Faster Time to Market**: Features reach users quicker.\\n- **Reduced Risk**: Smaller changes are easier to test and debug.\\n- **Higher Quality**: Automated tests catch bugs early.\\n\\n### Diagram\\n```mermaid\\ngraph LR\\n    Code[Code] -->|Commit| CI[Continuous Integration]\\n    CI -->|Build & Test| CD1[Continuous Delivery]\\n    CD1 -->|Manual Approval| Prod1[Staging/Prod]\\n    CD1 -->|Auto Deploy| CD2[Continuous Deployment]\\n    CD2 -->|Auto| Prod2[Production]\\n    style CI fill:#10b981,color:#fff\\n    style CD1 fill:#3b82f6,color:#fff\\n    style CD2 fill:#ef4444,color:#fff\\n```",
        "difficulty": "Easy",
        "tags": ["CI/CD", "DevOps Concepts"]
    },
    {
        "id": "devops-42",
        "question": "Difference between Continuous Delivery and Continuous Deployment.",
        "answer": "While both share the acronym 'CD', they represent different levels of automation.\\n\\n### Continuous Delivery\\n- **Automation**: Automates the entire release process up to the deployment to production.\\n- **Human Intervention**: Requires a **manual approval** or trigger to actually deploy to production.\\n- **Goal**: Ensure the code is always *ready* to be deployed.\\n\\n### Continuous Deployment\\n- **Automation**: Automates the entire process, including the deployment to production.\\n- **Human Intervention**: **No manual intervention** is required after code commit (if tests pass).\\n- **Goal**: Get changes to users as fast as possible.\\n\\n### Comparison Table\\n| Feature | Continuous Delivery | Continuous Deployment |\\n|---|---|---|\\n| **Prod Deploy** | Manual Trigger | Automated |\\n| **Risk** | Lower (human check) | Higher (fully automated) |\\n| **Speed** | Fast | Fastest |\\n\\n### Diagram\\n```mermaid\\ngraph TD\\n    Commit[Code Commit] --> Test[Automated Tests]\\n    Test --> Build[Build Artifact]\\n    Build --> Staging[Deploy to Staging]\\n    Staging -->|Manual Click| Prod1[Production: Delivery]\\n    Staging -->|Auto| Prod2[Production: Deployment]\\n    style Prod1 fill:#f59e0b,color:#fff\\n    style Prod2 fill:#ef4444,color:#fff\\n```",
        "difficulty": "Medium",
        "tags": ["CI/CD", "DevOps Concepts"]
    },
    {
        "id": "devops-43",
        "question": "What is a CI/CD Pipeline?",
        "answer": "A **CI/CD Pipeline** is a series of automated steps that a software change goes through from source code to production.\\n\\n### Typical Stages\\n1. **Source**: Triggered by a code commit or pull request.\\n2. **Build**: Code is compiled, dependencies are fetched, and artifacts (like Docker images) are created.\\n3. **Test**: Unit tests, integration tests, and security scans are executed.\\n4. **Deploy**: The artifact is deployed to staging and then production environments.\\n\\n### Diagram\\n```mermaid\\ngraph LR\\n    Source[Source] --> Build[Build] --> Test[Test] --> Deploy[Deploy]\\n    style Source fill:#f59e0b,color:#fff\\n    style Build fill:#3b82f6,color:#fff\\n    style Test fill:#10b981,color:#fff\\n    style Deploy fill:#ef4444,color:#fff\\n```",
        "difficulty": "Easy",
        "tags": ["CI/CD"]
    },
    {
        "id": "devops-44",
        "question": "Jenkins vs GitLab CI vs GitHub Actions.",
        "answer": "These are three of the most popular CI/CD tools, each with its own strengths.\\n\\n### 1. Jenkins\\n- **Type**: Self-hosted, open-source.\\n- **Pros**: Highly extensible with thousands of plugins, very mature.\\n- **Cons**: Requires management overhead, complex setup (Groovy pipelines).\\n\\n### 2. GitLab CI\\n- **Type**: Integrated with GitLab (Git repo + CI/CD).\\n- **Pros**: Built-in, YAML-based configuration, great auto-DevOps features.\\n- **Cons**: Tied to GitLab ecosystem.\\n\\n### 3. GitHub Actions\\n- **Type**: Integrated with GitHub.\\n- **Pros**: Huge marketplace of reusable actions, cloud-hosted runners, native GitHub integration.\\n- **Cons**: Can get expensive with high usage if not using self-hosted runners.\\n\\n### Comparison\\n| Feature | Jenkins | GitLab CI | GitHub Actions |\\n|---|---|---|---|\\n| **Hosting** | Self-hosted | Cloud / Self | Cloud / Self |\\n| **Config** | UI / Groovy | YAML | YAML |\\n| **Integration** | Plugin-based | Native | Native |\\n\\n### Diagram\\n```mermaid\\ngraph TD\\n    Developer[Developer] -->|Pushes Code| Repo[Repository]\\n    Repo -->|Triggers| CI[CI/CD Tool]\\n    subgraph Tools\\n        CI --> J[Jenkins]\\n        CI --> GL[GitLab CI]\\n        CI --> GHA[GitHub Actions]\\n    end\\n```",
        "difficulty": "Medium",
        "tags": ["CI/CD", "Tools"]
    },
    {
        "id": "devops-45",
        "question": "What are Artifacts in CI/CD?",
        "answer": "An **Artifact** is a file or set of files produced during the build stage of a CI/CD pipeline that is used in subsequent stages or saved for later use.\\n\\n### Examples\\n- **Compiled Code**: `.jar`, `.dll`, `.exe` files.\\n- **Packages**: npm packages, Python wheels, Debian packages.\\n- **Images**: Docker images stored in a registry.\\n- **Reports**: Test results, coverage reports, security scan reports.\\n\\n### Why they are important\\nThey ensure that the **exact same code** that was tested is the one being deployed to production, preventing 'it works on my machine' or 'different build' issues.\\n\\n### Diagram\\n```mermaid\\ngraph LR\\n    Source[Source Code] -->|Build Stage| Artifact[(Artifact: Docker Image)]\\n    Artifact -->|Test Stage| Test[Run Tests on Image]\\n    Artifact -->|Deploy Stage| Deploy[Deploy Image to K8s]\\n    style Artifact fill:#10b981,color:#fff\\n```",
        "difficulty": "Easy",
        "tags": ["CI/CD"]
    },
    {
        "id": "devops-46",
        "question": "Explain the concept of 'Build Once, Deploy Many'.",
        "answer": "**'Build Once, Deploy Many'** is a core principle of CI/CD where you compile and package your application only once at the beginning of the pipeline and then promote that same artifact through various environments (Dev, QA, Staging, Prod).\\n\\n### Why do this?\\n- **Consistency**: Guarantees that what you tested in QA is exactly what runs in Prod.\\n- **Speed**: Saves time by not rebuilding the app for every environment.\\n- **Reliability**: Eliminates environmental differences during the build process.\\n\\n### How to handle environment differences?\\nUse **Environment Variables** or externalized configuration (like Kubernetes ConfigMaps) to inject environment-specific settings (e.g., database URLs) into the immutable artifact at runtime.\\n\\n### Diagram\\n```mermaid\\ngraph LR\\n    Build[Build Artifact] --> QA[Deploy to QA]\\n    QA --> Stage[Deploy to Staging]\\n    Stage --> Prod[Deploy to Prod]\\n    Config[(Env Config)] --> QA\\n    Config --> Stage\\n    Config --> Prod\\n    style Build fill:#ef4444,color:#fff\\n```",
        "difficulty": "Medium",
        "tags": ["CI/CD", "Best Practices"]
    },
    {
        "id": "devops-47",
        "question": "What is GitOps?",
        "answer": "**GitOps** is an operational framework that takes DevOps best practices used for application development, such as version control, collaboration, compliance, and CI/CD, and applies them to infrastructure automation.\\n\\n### Core Principles\\n1. **Declarative**: The entire system is described declaratively (e.g., Kubernetes manifests).\\n2. **Git as Single Source of Truth**: The desired state of the system is stored in Git.\\n3. **Automated Delivery**: Changes to Git are automatically applied to the system.\\n4. **Reconciliation**: Software agents (like ArgoCD or Flux) continuously ensure the actual state matches the desired state in Git.\\n\\n### Diagram\\n```mermaid\\ngraph LR\\n    Dev[Developer] -->|Git Push| Git[Git Repository]\\n    Git -->|Webhook| Argo[ArgoCD / Flux]\\n    Argo -->|Syncs| K8s[Kubernetes Cluster]\\n    Argo -->|Alerts if| Drift[State Drift]\\n    style Argo fill:#10b981,color:#fff\\n```",
        "difficulty": "Hard",
        "tags": ["CI/CD", "GitOps", "Kubernetes"]
    },
    {
        "id": "devops-48",
        "question": "Blue-Green Deployment vs Canary Deployment.",
        "answer": "These are two popular deployment strategies used to reduce downtime and risk when releasing new software.\\n\\n### Blue-Green Deployment\\n- **How it works**: You maintain two identical environments. One is active (Blue) and one is idle (Green). You deploy the new version to Green, test it, and then switch the router/load balancer to point to Green. Green becomes the new Blue.\\n- **Pros**: Zero downtime, instant rollback by switching back.\\n- **Cons**: Doubles the resource cost.\\n\\n### Canary Deployment\\n- **How it works**: You roll out the new version to a small subset of users or servers first (the 'canary'). If it performs well, you gradually roll it out to the rest of the infrastructure.\\n- **Pros**: Tests new code with real production traffic on a small scale. Low blast radius.\\n- **Cons**: Complex to manage traffic routing and monitoring.\\n\\n### Diagram\\n```mermaid\\ngraph TD\\n    subgraph Blue-Green\\n        Router1[Router] -->|100%| Blue[Blue: v1]\\n        Router1 -.-X|0%| Green[Green: v2]\\n    end\\n    subgraph Canary\\n        Router2[Router] -->|95%| V1[v1 Prod]\\n        Router2 -->|5%| V2[v2 Canary]\\n    end\\n    style Green fill:#10b981,color:#fff\\n    style V2 fill:#f59e0b,color:#fff\\n```",
        "difficulty": "Hard",
        "tags": ["CI/CD", "Deployment Strategies"]
    },
    {
        "id": "devops-49",
        "question": "What is a Webhook?",
        "answer": "A **Webhook** is a way for an app to provide other applications with real-time information. It delivers data to other applications as it happens, meaning you get data immediately.\\n\\n### How it works in CI/CD\\n1. You make a git commit and push it to GitHub.\\n2. GitHub detects the event.\\n3. GitHub sends an HTTP POST request to a configured URL (e.g., your Jenkins server).\\n4. Jenkins receives the request and starts the CI/CD pipeline.\\n\\n### Diagram\\n```mermaid\\ngraph LR\\n    Git[GitHub] -->|HTTP POST: Push Event| CI[Jenkins / CI Tool]\\n    CI -->|Starts| Build[Build Pipeline]\\n    style Git fill:#333,color:#fff\\n```",
        "difficulty": "Easy",
        "tags": ["CI/CD", "Networking"]
    },
    {
        "id": "devops-50",
        "question": "How do you handle secrets in CI/CD pipelines?",
        "answer": "Handling secrets (passwords, API keys, certificates) securely in CI/CD is critical to prevent data leaks.\\n\\n### Best Practices\\n1. **Never Hardcode**: Never store secrets in plain text in your Git repository.\\n2. **Use CI/CD Variables**: Most tools (GitHub Actions, GitLab) allow you to define masked/protected variables that are injected at runtime.\\n3. **Use External Vaults**: For enterprise security, fetch secrets dynamically during the build from a tool like **HashiCorp Vault**, AWS Secrets Manager, or Azure Key Vault.\\n4. **Rotate Secrets**: Regularly change passwords and keys.\\n\\n### Diagram\\n```mermaid\\ngraph LR\\n    CI[CI Pipeline] -->|Fetch at Runtime| Vault[HashiCorp Vault]\\n    Vault -->|Return Secret| CI\\n    CI -->|Use in| Deploy[Deployment]\\n    style Vault fill:#ef4444,color:#fff\\n```",
        "difficulty": "Hard",
        "tags": ["CI/CD", "Security"]
    },
    {
        "id": "devops-51",
        "question": "What is the role of automated testing in CI/CD?",
        "answer": "Automated testing is the **heart** of a CI/CD pipeline. Without it, CI/CD becomes just a fast way to ship bugs to production.\\n\\n### Roles\\n- **Gatekeeper**: Prevents broken code from advancing to the next stage.\\n- **Feedback Loop**: Provides fast feedback to developers if their change broke something.\\n- **Confidence**: Gives the team confidence to deploy frequently.\\n\\n### Types of Tests in Pipeline\\n- **Unit Tests**: Test individual functions (fastest).\\n- **Integration Tests**: Test how components work together.\\n- **E2E Tests**: Test the entire application flow from the user's perspective (slowest).\\n\\n### Diagram\\n```mermaid\\ngraph TD\\n    Commit[Commit] --> Unit[Unit Tests]\\n    Unit -->|Pass| Int[Integration Tests]\\n    Int -->|Pass| E2E[E2E Tests]\\n    E2E -->|Pass| Deploy[Deploy]\\n    Unit -->|Fail| Stop[Stop & Notify]\\n    style Stop fill:#ef4444,color:#fff\\n```",
        "difficulty": "Medium",
        "tags": ["CI/CD", "Testing"]
    },
    {
        "id": "devops-52",
        "question": "Explain 'Shift Left' testing.",
        "answer": "**'Shift Left'** is a practice in software development where teams focus on quality, work on prevention instead of detection, and begin testing as early as possible in the lifecycle.\\n\\n### Traditional vs Shift Left\\n- **Traditional**: Testing happens at the end of the development cycle (on the right).\\n- **Shift Left**: Testing moves to the beginning of the cycle (to the left).\\n\\n### Benefits\\n- **Bugs are cheaper to fix**: Finding a bug during coding costs much less than finding it in production.\\n- **Better Code Quality**: Encourages developers to write testable code.\\n\\n### Diagram\\n```mermaid\\ngraph LR\\n    subgraph Traditional\\n        Plan1[Plan] --> Dev1[Dev] --> Test1[Test] --> Prod1[Prod]\\n    end\\n    subgraph Shift Left\\n        Plan2[Plan] --> TestPlan[Test Plan] --> Dev2[Dev + Unit Test] --> Test2[Automated Test] --> Prod2[Prod]\\n    end\\n    style Shift Left fill:#e0f2fe,stroke:#0369a1\\n```",
        "difficulty": "Medium",
        "tags": ["CI/CD", "Testing"]
    },
    {
        "id": "devops-53",
        "question": "What is a Container Registry and why is it needed?",
        "answer": "A **Container Registry** is a repository (or collection of repositories) used to store and access container images.\\n\\n### Why is it needed?\\n- **Storage**: Provides a central place to store heavy Docker images.\\n- **Versioning**: Allows you to tag images (e.g., `v1.0`, `latest`) and pull specific versions.\\n- **CI/CD Integration**: The CI pipeline pushes the built image to the registry, and the CD pipeline pulls it to deploy.\\n\\n### Examples\\n- **Public**: Docker Hub.\\n- **Cloud Provider**: AWS ECR, Google GCR/GAR, Azure ACR.\\n\\n### Diagram\\n```mermaid\\ngraph LR\\n    CI[CI Pipeline] -->|docker push| Reg[Container Registry]\\n    Reg -->|docker pull| K8s[Kubernetes Cluster]\\n    style Reg fill:#f59e0b,color:#fff\\n```",
        "difficulty": "Easy",
        "tags": ["CI/CD", "Docker"]
    },
    {
        "id": "devops-54",
        "question": "How do you implement rollbacks in CI/CD?",
        "answer": "A **Rollback** is the process of restoring the application to a previous stable state when a deployment fails or introduces bugs.\\n\\n### Strategies\\n1. **Git Revert**: Revert the bad commit in Git and let the CI/CD pipeline build and deploy the new 'reverted' commit. This is the safest way as it maintains history.\\n2. **Blue-Green Switch**: If using Blue-Green, simply point the router back to the 'Blue' (previous) environment.\\n3. **Kubernetes Rollback**: Use `kubectl rollout undo deployment/my-deployment` to instantly revert to the previous ReplicaSet.\\n\\n### Diagram\\n```mermaid\\ngraph TD\\n    Deploy[Deploy v2] -->|Bugs Found| Decision{Rollback?}\\n    Decision -->|Yes| RB[Trigger Rollback]\\n    RB -->|Option 1| Git[Git Revert & Re-deploy]\\n    RB -->|Option 2| K8s[K8s Rollout Undo]\\n    style Decision fill:#f59e0b,color:#fff\\n```",
        "difficulty": "Medium",
        "tags": ["CI/CD", "Deployment Strategies"]
    },
    {
        "id": "devops-55",
        "question": "What is Semantic Versioning (SemVer)?",
        "answer": "**Semantic Versioning** is a versioning scheme that uses a three-part number: **MAJOR.MINOR.PATCH**.\\n\\n### Rules\\n1. **MAJOR**: Incremented when you make incompatible API changes (Breaking changes).\\n2. **MINOR**: Incremented when you add functionality in a backwards-compatible manner.\\n3. **PATCH**: Incremented when you make backwards-compatible bug fixes.\\n\\n### Example: `2.3.1`\\n- `2`: Major version.\\n- `3`: Minor version.\\n- `1`: Patch version.\\n\\n### Why use it in CI/CD?\\nIt helps automated tools understand the risk of upgrading a dependency. For example, upgrading from `1.1.0` to `1.2.0` should be safe, but `1.1.0` to `2.0.0` might break things.\\n\\n### Diagram\\n```mermaid\\ngraph LR\\n    V1[1.0.0] -->|Bug Fix| V2[1.0.1]\\n    V2 -->|New Feature| V3[1.1.0]\\n    V3 -->|Breaking Change| V4[2.0.0]\\n    style V4 fill:#ef4444,color:#fff\\n```",
        "difficulty": "Easy",
        "tags": ["CI/CD", "Best Practices"]
    },
    {
        "id": "devops-56",
        "question": "Explain the concept of Infrastructure as Code (IaC) in CI/CD.",
        "answer": "**Infrastructure as Code (IaC)** is the managing and provisioning of infrastructure through code instead of through manual processes.\\n\\n### Role in CI/CD\\n- **Environment Consistency**: You can spin up identical testing environments dynamically using the same code that provisions production.\\n- **Version Control**: Infrastructure changes are tracked in Git, just like application code.\\n- **Automation**: CI/CD pipelines can automatically apply infrastructure changes (e.g., creating a new database) before deploying the application.\\n\\n### Tools\\nTerraform, CloudFormation, Ansible, Pulumi.\\n\\n### Diagram\\n```mermaid\\ngraph LR\\n    Code[Terraform Code] -->|CI/CD Pipeline| Cloud[Provision Cloud Resources]\\n    style Code fill:#6366f1,color:#fff\\n```",
        "difficulty": "Medium",
        "tags": ["CI/CD", "IaC"]
    },
    {
        "id": "devops-57",
        "question": "What is a 'Self-Hosted Runner'?",
        "answer": "A **Self-Hosted Runner** is a machine that you manage and maintain yourself to run jobs in a CI/CD pipeline (e.g., for GitHub Actions or GitLab CI), as opposed to using cloud-hosted runners provided by the platform.\\n\\n### Why use them?\\n- **Cost**: Can be cheaper for high-volume or long-running builds.\\n- **Customization**: You can install specific software or hardware (like GPUs) that cloud runners don't offer.\\n- **Security**: Can run within your private network, allowing access to internal resources without exposing them to the internet.\\n\\n### Cons\\nYou are responsible for scaling, maintaining, and securing the runner machines.\\n\\n### Diagram\\n```mermaid\\ngraph LR\\n    GHA[GitHub Actions Cloud] -->|Dispatches Job| SHR[Your Private Server: Self-Hosted Runner]\\n    SHR -->|Accesses| DB[(Internal Database)]\\n    style SHR fill:#10b981,color:#fff\\n```",
        "difficulty": "Medium",
        "tags": ["CI/CD", "Architecture"]
    },
    {
        "id": "devops-58",
        "question": "How do you optimize CI/CD pipeline speed?",
        "answer": "Slow pipelines kill developer productivity. Optimizing them is a key DevOps task.\\n\\n### Optimization Techniques\\n1. **Caching**: Cache dependencies (e.g., `node_modules`, maven packages) between runs.\\n2. **Parallelization**: Run tests or builds in parallel across multiple runners.\\n3. **Docker Layer Caching**: Order Dockerfile commands so that layers that change less frequently are at the top.\\n4. **Fail Fast**: Run fast tests (Unit) before slow tests (E2E) so the pipeline fails quickly if there are errors.\\n5. **Incremental Builds**: Only build what has changed.\\n\\n### Diagram\\n```mermaid\\ngraph TD\\n    subgraph Slow Pipeline\\n        B1[Build: 5m] --> T1[Test1: 5m] --> T2[Test2: 5m]\\n    end\\n    subgraph Fast Pipeline\\n        B2[Build with Cache: 1m] --> T3[Test1: 5m]\\n        B2 --> T4[Test2: 5m]\\n    end\\n    style Fast Pipeline fill:#e0f2fe,stroke:#0369a1\\n```",
        "difficulty": "Hard",
        "tags": ["CI/CD", "Optimization"]
    },
    {
        "id": "devops-59",
        "question": "What is 'Linting' and why is it part of CI?",
        "answer": "**Linting** is the automated checking of your source code for programmatic and stylistic errors.\\n\\n### Why it's in CI\\n- **Code Quality**: Ensures that the code follows team-agreed standards (e.g., indentation, naming conventions).\\n- **Bug Prevention**: Linter tools can catch potential bugs (like unused variables or unreachable code) before they even run.\\n- **Consistency**: Makes the codebase look like it was written by a single person.\\n\\n### Examples\\nESLint (JavaScript), Pylint (Python), RuboCop (Ruby).\\n\\n### Diagram\\n```mermaid\\ngraph LR\\n    Commit[Code Commit] --> Lint[Linter Check]\\n    Lint -->|Fail: Style Error| Reject[Reject Commit]\\n    Lint -->|Pass| Build[Proceed to Build]\\n    style Reject fill:#ef4444,color:#fff\\n```",
        "difficulty": "Easy",
        "tags": ["CI/CD", "Code Quality"]
    },
    {
        "id": "devops-60",
        "question": "Explain the difference between Unit, Integration, and E2E tests in a pipeline.",
        "answer": "These tests form the 'Testing Pyramid' and represent different levels of scope and speed.\\n\\n### 1. Unit Tests\\n- **Scope**: Individual functions or classes.\\n- **Speed**: Very fast (milliseconds).\\n- **Isolation**: High (uses mocks for external dependencies).\\n\\n### 2. Integration Tests\\n- **Scope**: How different modules or services interact.\\n- **Speed**: Medium (seconds).\\n- **Isolation**: Medium (may use a real test database).\\n\\n### 3. E2E (End-to-End) Tests\\n- **Scope**: The entire application flow from the user's perspective.\\n- **Speed**: Slow (minutes).\\n- **Isolation**: Low (requires a full running environment).\\n\\n### Diagram\\n```mermaid\\ngraph TD\\n    E2E[E2E Tests: Slow, Expensive] --- Int[Integration Tests] --- Unit[Unit Tests: Fast, Cheap]\\n    style Unit fill:#10b981,color:#fff\\n    style Int fill:#f59e0b,color:#fff\\n    style E2E fill:#ef4444,color:#fff\\n```",
        "difficulty": "Medium",
        "tags": ["CI/CD", "Testing"]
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
