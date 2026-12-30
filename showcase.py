"""Public lab descriptions and replaceable gallery illustrations. No network access."""
from pathlib import Path

# Each pair represents a host and what runs on it or connects to it.
LAB = (
    (("rocky", "Rocky Linux 9", "Monitoring host", "server", "operations-stack",
      "I use this always-on Linux server to run my monitoring stack. Node Exporter collects host metrics so I can check CPU, memory and disk use in Grafana.",
      ("Rocky Linux", "Node Exporter", "Docker")),
     ("docker", "Docker stack", "Observability", "stack", "operations-stack",
      "Docker Compose starts my monitoring services together. Prometheus collects metrics from the host and containers, Grafana displays them and Uptime Kuma checks availability.",
      ("Compose", "Prometheus", "Grafana", "cAdvisor"))),
    (("domain", "Windows Server", "Domain controller", "windows", "enterprise-lab",
      "My Windows Server 2022 lab runs Active Directory and DNS. I use the domain to practice managing accounts and resolving names across virtual machines.",
      ("Hyper-V", "Active Directory", "DNS")),
     ("client", "Windows 11", "Domain client", "monitor", "enterprise-lab",
      "I joined this Windows 11 virtual machine to the lab domain. It gives me a client for testing sign-ins, name resolution and changes to Group Policy.",
      ("Windows 11", "Hyper-V", "Group Policy"))),
    (("labvm", "Rocky Linux VM", "Container host", "cube", "container-delivery",
      "A separate Rocky Linux virtual machine gives me room to experiment with Docker images and Kubernetes while the monitoring server keeps running.",
      ("Rocky Linux", "Docker", "GitLab CI/CD")),
     ("minikube", "Minikube", "Local cluster", "cluster", "container-delivery",
      "I use Minikube for a local Kubernetes cluster. With kubectl I can inspect pods, check deployments and follow logs as I work through a release.",
      ("Kubernetes", "Minikube", "kubectl"))),
)

# Each slot has a title, a caption and fallback art. A matching screenshot
# in static/screenshots/<project>/ replaces the art at render time.
GALLERIES = {
    "operations-stack": [
        ("Host metrics", "Node Exporter exposes Linux host metrics. Prometheus collects them for Grafana dashboards.",
         (("server", "Node Exporter"), ("database", "Prometheus"), ("chart", "Grafana"))),
        ("Container monitoring", "cAdvisor provides CPU and memory metrics for the containers in my Docker stack.",
         (("stack", "Docker"), ("pulse", "cAdvisor"), ("chart", "Metrics"))),
        ("Service checks", "Uptime Kuma checks whether services are reachable, independently of the resource charts.",
         (("pulse", "Uptime Kuma"), ("network", "Service"), ("check", "Response"))),
    ],
    "enterprise-lab": [
        ("Virtual machines", "Hyper-V hosts the Windows Server lab and its Windows 11 client.",
         (("server", "Server 2022"), ("cube", "Hyper-V"), ("monitor", "Windows 11"))),
        ("Domain services", "I configured Active Directory and DNS together on the domain controller.",
         (("users", "Directory"), ("windows", "Domain controller"), ("network", "DNS"))),
        ("Domain join", "The Windows 11 client uses DNS to find the domain controller and join the domain.",
         (("monitor", "Windows 11"), ("network", "DNS lookup"), ("check", "Domain join"))),
    ],
    "container-delivery": [
        ("Pipeline", "A GitLab pipeline builds a container image and publishes it to a registry.",
         (("branch", "GitLab CI"), ("cube", "Build"), ("database", "Registry"))),
        ("Image packaging", "Docker packages application code and its dependencies into a reusable image.",
         (("code", "Source"), ("stack", "Docker"), ("cube", "Image"))),
        ("Cluster inspection", "I use kubectl to inspect workloads and read pod logs in my local Minikube cluster.",
         (("terminal", "kubectl"), ("cluster", "Minikube"), ("logs", "Pod logs"))),
    ],
    "mori-gaming-today": [
        ("Channel banner", "The blue command center artwork ties the website to my gaming channel.", "mori-banner.webp"),
        ("Meet MO-X", "MO-X is the robot mascot that welcomes visitors to Mori Gaming Today.", "mori-mox.webp"),
        ("Game news", "The feed handler keeps a dated copy of the last successful update for each source.",
         (("network", "Game feeds"), ("database", "Cache"), ("monitor", "News filters"))),
    ],
    "backup-recovery": [
        ("Configuration backups", "The backup workflow keeps Compose files and service configuration on a separate drive.",
         (("logs", "Config"), ("terminal", "Backup script"), ("database", "Separate drive"))),
        ("Disk maintenance", "I check Hyper-V checkpoints and virtual disks before making storage changes.",
         (("cube", "Hyper-V"), ("database", "Virtual disk"), ("check", "Disk check"))),
        ("Recovery checks", "A recovery drill verifies the restored configuration and records the steps for the next run.",
         (("database", "Backup"), ("server", "Restore"), ("logs", "Test notes"))),
    ],
}
SCREENSHOTS = Path(__file__).parent / "static" / "screenshots"


def gallery_for(slug):
    result = []
    for index, (title, caption, art) in enumerate(GALLERIES[slug], 1):
        relative = next((f"{slug}/{index:02}.{ext}" for ext in ("webp", "png", "jpg", "jpeg")
                         if (SCREENSHOTS / slug / f"{index:02}.{ext}").is_file()), None)
        if relative:
            result.append(dict(title=title, caption=caption, label="Screenshot", image=f"screenshots/{relative}"))
        elif isinstance(art, str):
            result.append(dict(title=title, caption=caption, label="Artwork", image=art))
        else:
            result.append(dict(title=title, caption=caption, label="Illustration", diagram=art))
    return result
