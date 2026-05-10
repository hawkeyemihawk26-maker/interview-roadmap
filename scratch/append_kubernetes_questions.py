import json
import os

new_questions = [
    {
        "id": "devops-21",
        "question": "What is the difference between a Pod and a Container in Kubernetes?",
        "answer": "While they are related, a **Pod** and a **Container** are distinct concepts in Kubernetes.\\n\\n### 1. Container\\nA container is a lightweight, standalone, executable package that includes everything needed to run a piece of software (code, runtime, tools, libraries, settings).\\n\\n### 2. Pod\\nA Pod is the smallest deployable unit in Kubernetes. It represents a single instance of a running process in your cluster. A Pod can contain **one or more containers**.\\n\\n### Key Differences\\n- **Isolation**: Containers are isolated from each other. Containers inside a Pod share the same network namespace (IP and ports) and storage volumes.\\n- **Lifecycle**: Pods are ephemeral. If a Pod dies, it is replaced by a new one with a new IP. Containers inside the Pod share the Pod's lifecycle.\\n- **Communication**: Containers in the same Pod can communicate via `localhost`.\\n\\n### Diagram\\n```mermaid\\ngraph TD\\n    subgraph Pod [Pod IP: 10.244.1.5]\\n        C1[Container 1: Web App] -->|localhost:8080| C2[Container 2: Log Mutator]\\n        Vol[(Shared Volume)] -->C1\\n        Vol --> C2\\n    end\\n    style Pod fill:#e0f2fe,stroke:#0369a1\\n```",
        "difficulty": "Easy",
        "tags": ["Kubernetes", "Architecture"]
    },
    {
        "id": "devops-22",
        "question": "Explain Kubernetes Architecture (Control Plane vs Worker Nodes).",
        "answer": "Kubernetes follows a master-worker architecture. It is divided into two main parts: the **Control Plane** and **Worker Nodes**.\\n\\n### 1. Control Plane (Master)\\nThe Control Plane makes global decisions about the cluster (e.g., scheduling), and detects and responds to cluster events.\\n- **API Server**: The front end for the control plane. It exposes the Kubernetes API.\\n- **etcd**: Consistent and highly-available key value store used as Kubernetes' backing store for all cluster data.\\n- **Scheduler**: Watches for newly created Pods with no assigned node, and selects a node for them to run on.\\n- **Controller Manager**: Runs controller processes (e.g., Node Controller, Job Controller).\\n\\n### 2. Worker Nodes\\nWorker nodes maintain running pods and provide the Kubernetes runtime environment.\\n- **Kubelet**: An agent that runs on each node in the cluster. It makes sure that containers are running in a Pod.\\n- **Kube-proxy**: A network proxy that runs on each node in your cluster, maintaining network rules.\\n- **Container Runtime**: The software responsible for running containers (e.g., Docker, containerd).\\n\\n### Architecture Diagram\\n```mermaid\\ngraph TD\\n    subgraph Control Plane\\n        API[API Server] --> etcd[(etcd)]\\n        API --> Sch[Scheduler]\\n        API --> CM[Controller Manager]\\n    end\\n    subgraph Worker Node\\n        Kub[Kubelet] --> API\\n        KP[Kube-proxy]\\n        CR[Container Runtime] --> Kub\\n    end\\n    UI[kubectl / Client] --> API\\n    style Control Plane fill:#fef3c7,stroke:#d97706\\n    style Worker Node fill:#e0f2fe,stroke:#0369a1\\n```",
        "difficulty": "Hard",
        "tags": ["Kubernetes", "Architecture"]
    },
    {
        "id": "devops-23",
        "question": "What are the different types of Services in Kubernetes?",
        "answer": "A Kubernetes Service is an abstract way to expose an application running on a set of Pods as a network service.\\n\\n### Types of Services\\n1. **ClusterIP (Default)**: Exposes the Service on a cluster-internal IP. Choosing this value makes the Service only reachable from within the cluster.\\n2. **NodePort**: Exposes the Service on each Node's IP at a static port (the NodePort). You can contact the NodePort Service, from outside the cluster, by requesting `<NodeIP>:<NodePort>`.\\n3. **LoadBalancer**: Exposes the Service externally using a cloud provider's load balancer.\\n4. **ExternalName**: Maps the Service to the contents of the `externalName` field (e.g., `foo.bar.example.com`), by returning a CNAME record.\\n\\n### Comparison Table\\n| Type | Reachability | Use Case |\\n|---|---|---|\\n| **ClusterIP** | Internal Only | Internal microservices communication |\\n| **NodePort** | External | Development/Testing, simple external access |\\n| **LoadBalancer** | External | Production traffic on Cloud Providers |\\n| **ExternalName** | External | Mapping to external services (e.g., databases) |\\n\\n### Diagram\\n```mermaid\\ngraph TD\\n    Client[External Client] -->|Traffic| LB[Load Balancer]\\n    LB -->|Port 80| NP[NodePort 30000]\\n    NP -->|TargetPort| CIP[ClusterIP]\\n    CIP -->|Port| Pod[Pods]\\n    style LB fill:#10b981,color:#fff\\n    style CIP fill:#6366f1,color:#fff\\n```",
        "difficulty": "Medium",
        "tags": ["Kubernetes", "Networking"]
    },
    {
        "id": "devops-24",
        "question": "How does Ingress differ from a NodePort Service?",
        "answer": "While both allow external traffic into the cluster, they operate at different layers and scale differently.\\n\\n### NodePort\\n- **Layer**: L4 (Transport Layer).\\n- **Function**: Opens a specific port on all nodes. Traffic is forwarded to the service.\\n- **Limitation**: Hard to manage many services (requires many ports), no URL routing, no SSL termination at the service level.\\n\\n### Ingress\\n- **Layer**: L7 (Application Layer).\\n- **Function**: Sits in front of multiple services and acts as a 'smart router' or entry point.\\n- **Features**: URL-based routing (e.g., `/api` -> service A, `/web` -> service B), SSL/TLS termination, name-based virtual hosting.\\n\\n### Diagram\\n```mermaid\\ngraph TD\\n    Client[Client] -->|HTTP/HTTPS| Ing[Ingress Controller]\\n    Ing -->|/api| SvcA[Service A]\\n    Ing -->|/web| SvcB[Service B]\\n    SvcA --> PodA[Pods A]\\n    SvcB --> PodB[Pods B]\\n    style Ing fill:#10b981,color:#fff\\n```",
        "difficulty": "Medium",
        "tags": ["Kubernetes", "Networking"]
    },
    {
        "id": "devops-25",
        "question": "Explain the difference between ConfigMaps and Secrets.",
        "answer": "Both are used to inject configuration data into pods, but they handle sensitivity differently.\\n\\n### ConfigMap\\n- **Purpose**: Used to store non-confidential data in key-value pairs.\\n- **Use Case**: Application configuration files, environment variables, command-line arguments.\\n- **Security**: Stored in plain text.\\n\\n### Secret\\n- **Purpose**: Used to store sensitive data.\\n- **Use Case**: Passwords, OAuth tokens, SSH keys.\\n- **Security**: Stored as base64 encoded strings (not encrypted by default in etcd unless configured).\\n\\n### Consumption Methods\\nBoth can be consumed as: 1. Environment variables, 2. Files in a volume.\\n\\n### Diagram\\n```mermaid\\ngraph TD\\n    subgraph Cluster\\n        CM[ConfigMap: APP_COLOR=blue] -->|Inject| Pod[Pod]\\n        Sec[Secret: DB_PASS=base64] -->|Inject| Pod\\n    end\\n    style Sec fill:#ef4444,color:#fff\\n    style CM fill:#10b981,color:#fff\\n```",
        "difficulty": "Easy",
        "tags": ["Kubernetes", "Configuration"]
    },
    {
        "id": "devops-26",
        "question": "What is a PersistentVolume (PV) and PersistentVolumeClaim (PVC)?",
        "answer": "Kubernetes separates storage administration from storage consumption using **PV** and **PVC**.\\n\\n### 1. PersistentVolume (PV)\\nA piece of storage in the cluster that has been provisioned by an administrator or dynamically provisioned using Storage Classes. It is a resource in the cluster just like a node is a cluster resource.\\n\\n### 2. PersistentVolumeClaim (PVC)\\nA request for storage by a user. It is similar to a Pod. Pods consume node resources and PVCs consume PV resources.\\n\\n### Workflow\\n1. Admin creates a PV (or it's created dynamically).\\n2. Developer creates a PVC requesting a specific size and access mode.\\n3. Kubernetes binds the PVC to a suitable PV.\\n4. Pod uses the PVC as a volume.\\n\\n### Diagram\\n```mermaid\\ngraph LR\\n    Pod[Pod] -->|Uses| PVC[PVC]\\n    PVC -->|Binds to| PV[PV]\\n    PV -->|Points to| Disk[(Cloud Disk / NFS)]\\n    style PV fill:#10b981,color:#fff\\n    style PVC fill:#6366f1,color:#fff\\n```",
        "difficulty": "Medium",
        "tags": ["Kubernetes", "Storage"]
    },
    {
        "id": "devops-27",
        "question": "Difference between Deployment and StatefulSet.",
        "answer": "Both manage pods based on a spec, but they are designed for different types of applications.\\n\\n### Deployment\\n- **Use Case**: Stateless applications (e.g., web servers).\\n- **Pod Identity**: Pods are interchangeable and have random names (e.g., `web-ab12cd`).\\n- **Storage**: Usually share the same volume or have no state.\\n\\n### StatefulSet\\n- **Use Case**: Stateful applications (e.g., databases like MySQL, MongoDB, Kafka).\\n- **Pod Identity**: Pods have unique, persistent IDs (e.g., `db-0`, `db-1`). They are created and deleted in order.\\n- **Storage**: Each pod gets its own dedicated volume that persists across pod rescheduling.\\n\\n### Diagram\\n```mermaid\\ngraph TD\\n    subgraph Deployment\\n        P1[app-random1] <--> P2[app-random2]\\n    end\\n    subgraph StatefulSet\\n        S1[db-0] --> S2[db-1] --> S3[db-2]\\n        S1 --> V1[(Vol 0)]\\n        S2 --> V2[(Vol 1)]\\n        S3 --> V3[(Vol 2)]\\n    end\\n    style StatefulSet fill:#fef3c7,stroke:#d97706\\n```",
        "difficulty": "Hard",
        "tags": ["Kubernetes", "Workloads"]
    },
    {
        "id": "devops-28",
        "question": "What is a DaemonSet and when would you use it?",
        "answer": "A **DaemonSet** ensures that all (or some) Nodes run a copy of a Pod.\\n\\n### Use Cases\\n1. **Cluster Storage Daemons**: Running `ceph`, `glusterd` on each node.\\n2. **Logs Collection Daemons**: Running `fluentd` or `logstash` on every node to collect logs.\\n3. **Node Monitoring Daemons**: Running Prometheus Node Exporter, `collectd`, Datadog agent on every node.\\n\\n### Behavior\\nAs nodes are added to the cluster, Pods are added to them. As nodes are removed from the cluster, those Pods are garbage collected.\\n\\n### Diagram\\n```mermaid\\ngraph TD\\n    subgraph Node 1\\n        P1[App Pod] --X DS1[DaemonSet Pod: Logs]\\n    end\\n    subgraph Node 2\\n        P2[App Pod] --X DS2[DaemonSet Pod: Logs]\\n    end\\n    subgraph Node 3\\n        P3[App Pod] --X DS3[DaemonSet Pod: Logs]\\n    end\\n    style DS1 fill:#ef4444,color:#fff\\n    style DS2 fill:#ef4444,color:#fff\\n    style DS3 fill:#ef4444,color:#fff\\n```",
        "difficulty": "Medium",
        "tags": ["Kubernetes", "Workloads"]
    },
    {
        "id": "devops-29",
        "question": "How do Liveness, Readiness, and Startup probes work?",
        "answer": "Probes are used to check the health of containers in a Pod.\\n\\n### 1. Liveness Probe\\n- **Purpose**: Checks if the container is alive. If it fails, Kubernetes kills the container and starts a new one (based on restart policy).\\n- **Use Case**: Catching deadlocks where the app is running but cannot make progress.\\n\\n### 2. Readiness Probe\\n- **Purpose**: Checks if the container is ready to respond to requests. If it fails, the endpoints controller removes the Pod's IP address from all Services.\\n- **Use Case**: App is loading large data or warming up cache and shouldn't receive traffic yet.\\n\\n### 3. Startup Probe\\n- **Purpose**: Checks if the application within the container is started. All other probes are disabled until it succeeds.\\n- **Use Case**: Slow-starting legacy applications.\\n\\n### Diagram\\n```mermaid\\ngraph LR\\n    Start[Container Start] --> SP{Startup Probe}\\n    SP -->|Fail| Kill[Kill Container]\\n    SP -->|Pass| Run[Running]\\n    Run --> LP{Liveness Probe}\\n    LP -->|Fail| Kill\\n    Run --> RP{Readiness Probe}\\n    RP -->|Fail| NoTraffic[Remove from Service]\\n    RP -->|Pass| Traffic[Receive Traffic]\\n    style SP fill:#f59e0b,color:#fff\\n    style LP fill:#ef4444,color:#fff\\n    style RP fill:#10b981,color:#fff\\n```",
        "difficulty": "Hard",
        "tags": ["Kubernetes", "Health Checks"]
    },
    {
        "id": "devops-30",
        "question": "Explain Taints, Tolerations, and Node Affinity.",
        "answer": "These features allow you to control which pods get scheduled on which nodes.\\n\\n### 1. Taints\\nApplied to **Nodes**. They repel pods. A node with a taint will not accept pods that do not tolerate that taint.\\n\\n### 2. Tolerations\\nApplied to **Pods**. They allow (but do not require) the pods to schedule on nodes with matching taints.\\n\\n### 3. Node Affinity\\nA property of **Pods** that attracts them to a set of nodes (either as a hard or soft preference). It is similar to `nodeSelector` but more expressive.\\n\\n### Summary\\n- **Taints/Tolerations**: Used to keep pods *away* from nodes.\\n- **Affinity**: Used to attract pods *to* nodes.\\n\\n### Diagram\\n```mermaid\\ngraph TD\\n    Pod1[Pod: No Toleration] -->|Rejected| Node1[Node: Tainted]\\n    Pod2[Pod: Has Toleration] -->|Allowed| Node1\\n    Pod3[Pod: Affinity=Blue] -->|Attracted| Node2[Node: Label=Blue]\\n    style Node1 fill:#ef4444,color:#fff\\n    style Node2 fill:#10b981,color:#fff\\n```",
        "difficulty": "Hard",
        "tags": ["Kubernetes", "Scheduling"]
    },
    {
        "id": "devops-31",
        "question": "What is the role of etcd in Kubernetes?",
        "answer": "**etcd** is a consistent and highly-available key-value store used as Kubernetes' backing store for all cluster data.\\n\\n### Key Functions\\n1. **Single Source of Truth**: It stores the entire state of the cluster (configs, secrets, running pods, etc.).\\n2. **Consistency**: Uses the Raft consensus algorithm to ensure all nodes agree on the state.\\n3. **Watch Mechanism**: Allows components like the API Server to watch for changes and react (e.g., schedule a pod when a deployment is created).\\n\\n### Crucial Note\\nIf etcd is lost, the cluster state is lost. Regular backups of etcd are critical for disaster recovery.\\n\\n### Diagram\\n```mermaid\\ngraph TD\\n    API[API Server] <-->|Write/Read| etcd[(etcd)]\\n    Sch[Scheduler] --> API\\n    CM[Controller Manager] --> API\\n    style etcd fill:#ef4444,color:#fff\\n```",
        "difficulty": "Hard",
        "tags": ["Kubernetes", "Architecture"]
    },
    {
        "id": "devops-32",
        "question": "How does the Horizontal Pod Autoscaler (HPA) work?",
        "answer": "The **HPA** automatically scales the number of Pods in a replication controller, deployment, replica set, or stateful set based on observed CPU utilization (or custom metrics).\\n\\n### How it Works\\n1. HPA queries the Metrics Server for resource usage.\\n2. It calculates the desired number of replicas using a formula: `desiredReplicas = ceil[currentReplicas * ( currentMetricValue / desiredMetricValue )]`.\\n3. It updates the replica count in the target resource (e.g., Deployment).\\n\\n### Diagram\\n```mermaid\\ngraph TD\\n    MS[Metrics Server] -->|1. Usage Data| HPA[HPA Controller]\\n    HPA -->|2. Scale Decision| Dep[Deployment]\\n    Dep -->|3. Create/Delete| Pods[Pods]\\n    style HPA fill:#10b981,color:#fff\\n```",
        "difficulty": "Medium",
        "tags": ["Kubernetes", "Scaling"]
    },
    {
        "id": "devops-33",
        "question": "What are Network Policies in Kubernetes?",
        "answer": "By default, pods are non-isolated; they accept traffic from any source. **Network Policies** allow you to control traffic flow at the IP address or port level, similar to a firewall.\\n\\n### Key Concepts\\n- **Isolation**: Pods become isolated when a NetworkPolicy selects them.\\n- **Selectors**: Use label selectors to identify source/destination pods.\\n- **Policy Types**: Ingress (incoming) and Egress (outgoing).\\n\\n### Requirement\\nYou must use a networking solution (CNI) that supports NetworkPolicy (e.g., Calico, Cilium). Flannel does NOT support NetworkPolicy.\\n\\n### Diagram\\n```mermaid\\ngraph TD\\n    subgraph Allowed\\n        PodA[Web Pod] -->|Allowed| PodB[DB Pod]\\n    end\\n    subgraph Denied\\n        PodC[Stranger Pod] -.-X|Blocked by Policy| PodB\\n    end\\n    style PodB fill:#10b981,color:#fff\\n```",
        "difficulty": "Hard",
        "tags": ["Kubernetes", "Security", "Networking"]
    },
    {
        "id": "devops-34",
        "question": "Explain RBAC (Role-Based Access Control) in Kubernetes.",
        "answer": "**RBAC** is a method of regulating access to computer or network resources based on the roles of individual users within an enterprise.\\n\\n### Key Resources\\n1. **Role**: Rules that represent a set of permissions within a namespace.\\n2. **ClusterRole**: Same as Role, but cluster-wide.\\n3. **RoleBinding**: Grants the permissions defined in a role to a user or set of users within a namespace.\\n4. **ClusterRoleBinding**: Grants access cluster-wide.\\n\\n### Diagram\\n```mermaid\\ngraph LR\\n    User[User / ServiceAccount] -->|Bound by| RB[RoleBinding]\\n    RB -->|Grants| Role[Role: read pods]\\n    style Role fill:#10b981,color:#fff\\n```",
        "difficulty": "Hard",
        "tags": ["Kubernetes", "Security"]
    },
    {
        "id": "devops-35",
        "question": "What is Helm and how does it help in Kubernetes?",
        "answer": "**Helm** is a package manager for Kubernetes. It helps you manage Kubernetes applications through **Charts**.\\n\\n### Why use Helm?\\n- **Manage Complexity**: Charts define, install, and upgrade even the most complex K8s apps.\\n- **Easy Updates**: Take the pain out of updates with in-place upgrades and custom hooks.\\n- **Sharing**: Charts are easy to version, share, and host on public or private servers.\\n- **Rollbacks**: Use `helm rollback` to easily roll back to a previous release.\\n\\n### Components\\n- **Chart**: A bundle of information necessary to create an instance of a Kubernetes application.\\n- **Release**: A running instance of a chart with a specific config.\\n\\n### Diagram\\n```mermaid\\ngraph LR\\n    HelmCLI[Helm CLI] -->|helm install| Cluster[K8s Cluster]\\n    HelmCLI -->|Fetches| Repo[Helm Chart Repository]\\n    style HelmCLI fill:#6366f1,color:#fff\\n```",
        "difficulty": "Medium",
        "tags": ["Kubernetes", "Tools"]
    },
    {
        "id": "devops-36",
        "question": "Difference between a Job and a CronJob in Kubernetes.",
        "answer": "Both are used for running short-lived tasks to completion, but they differ in execution timing.\\n\\n### Job\\n- **Purpose**: Creates one or more Pods and ensures that a specified number of them successfully terminate.\\n- **Use Case**: Database migrations, batch processing, backups (one-off).\\n\\n### CronJob\\n- **Purpose**: Manages Jobs on a time-based schedule.\\n- **Use Case**: Nightly backups, sending automated emails, cleanup tasks.\\n- **Format**: Uses standard cron format (e.g., `0 * * * *`).\\n\\n### Diagram\\n```mermaid\\ngraph TD\\n    CJ[CronJob] -->|Creates at schedule| J[Job]\\n    J -->|Creates| P[Pod]\\n    P -->|Completes| Success[Succeeded]\\n    style CJ fill:#f59e0b,color:#fff\\n```",
        "difficulty": "Easy",
        "tags": ["Kubernetes", "Workloads"]
    },
    {
        "id": "devops-37",
        "question": "What is the difference between Resource Requests and Limits?",
        "answer": "Kubernetes allows you to specify how much CPU and memory a container needs and can use.\\n\\n### Requests\\n- **Definition**: The minimum amount of resources guaranteed to the container.\\n- **Use**: The scheduler uses requests to decide which node to place the Pod on.\\n\\n### Limits\\n- **Definition**: The maximum amount of resources a container can use.\\n- **Behavior**: If a container exceeds its memory limit, it is OOM (Out of Memory) killed. If it exceeds CPU limit, it is throttled.\\n\\n### Diagram\\n```mermaid\\ngraph TD\\n    subgraph Node Resources\\n        direction TB\\n        L[Limit: 1GB] --- R[Request: 500MB] --- G[Guaranteed]\\n    end\\n    style L fill:#ef4444,color:#fff\\n    style R fill:#10b981,color:#fff\\n```",
        "difficulty": "Medium",
        "tags": ["Kubernetes", "Resource Management"]
    },
    {
        "id": "devops-38",
        "question": "How does Kube-proxy work?",
        "answer": "**Kube-proxy** is a network proxy that runs on each node in your cluster. It maintains network rules on nodes. These network rules allow network communication to your Pods from network sessions inside or outside of your cluster.\\n\\n### Modes\\n1. **iptables mode**: Default mode. It installs iptables rules to trap traffic to Service IPs and redirect it to Pods.\\n2. **IPVS mode**: Better performance for large clusters. Uses Linux Virtual Server.\\n3. **Userspace mode**: Legacy mode, slow.\\n\\n### Diagram\\n```mermaid\\ngraph TD\\n    Client[Client] -->|To Service IP| Node[Node]\\n    Node -->|Iptables Rules| Pod[Target Pod]\\n    style Node fill:#fef3c7,stroke:#d97706\\n```",
        "difficulty": "Hard",
        "tags": ["Kubernetes", "Networking"]
    },
    {
        "id": "devops-39",
        "question": "What is a CNI (Container Network Interface) in Kubernetes?",
        "answer": "Kubernetes does not provide a default network implementation. Instead, it defines a specification called **CNI** that networking plugins must implement.\\n\\n### Role of CNI\\n1. Assigns IP addresses to Pods.\\n2. Enables communication between Pods on the same node and across different nodes.\\n3. (Optionally) Implements Network Policies.\\n\\n### Common CNI Plugins\\n- **Flannel**: Simple, easy to set up, no network policy support.\\n- **Calico**: High performance, supports network policies.\\n- **Cilium**: Uses eBPF, high performance, security focused.\\n\\n### Diagram\\n```mermaid\\ngraph LR\\n    PodA[Pod A on Node 1] -->|Overlay Network| CNI[CNI Plugin] --> PodB[Pod B on Node 2]\\n    style CNI fill:#6366f1,color:#fff\\n```",
        "difficulty": "Hard",
        "tags": ["Kubernetes", "Networking"]
    },
    {
        "id": "devops-40",
        "question": "Explain the Pod Lifecycle in Kubernetes.",
        "answer": "Pods follow a defined lifecycle, starting in the `Pending` phase, moving through `Running` if at least one primary container starts OK, and then either `Succeeded` or `Failed` depending on how the containers in the Pod terminated.\\n\\n### Phases\\n1. **Pending**: The Pod has been accepted by the cluster, but one or more of the containers has not been set up and made ready to run.\\n2. **Running**: The Pod has been bound to a node, and all of the containers have been created. At least one container is still running, or is in the process of starting or restarting.\\n3. **Succeeded**: All containers in the Pod have terminated in success, and will not be restarted.\\n4. **Failed**: All containers in the Pod have terminated, and at least one container has terminated in failure.\\n5. **Unknown**: For some reason the state of the Pod cannot be obtained.\\n\\n### Diagram\\n```mermaid\\ngraph TD\\n    Pending[Pending] --> Running[Running]\\n    Running --> Succeeded[Succeeded]\\n    Running --> Failed[Failed]\\n    style Pending fill:#f59e0b,color:#fff\\n    style Running fill:#10b981,color:#fff\\n    style Succeeded fill:#3b82f6,color:#fff\\n    style Failed fill:#ef4444,color:#fff\\n```",
        "difficulty": "Medium",
        "tags": ["Kubernetes", "Lifecycle"]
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
