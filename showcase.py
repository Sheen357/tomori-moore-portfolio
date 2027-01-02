"""Public lab descriptions and replaceable gallery illustrations. No network access."""
from pathlib import Path

# Each branch represents a host and what runs on it or connects to it.
LAB = (
    (("rocky", "Rocky Linux 9", "Monitoring and DNS", "server", "operations-stack",
      "My always-on Rocky Linux host runs Pi-hole and the Flask dashboard I moved from a VM. Node Exporter supplies the host metrics.",
      ("Rocky Linux", "Node Exporter", "Docker")),
     ("docker", "Docker stack", "Observability", "stack", "operations-stack",
      "Docker Compose starts my monitoring services together. Prometheus collects metrics from the host and containers, Grafana displays them and Uptime Kuma checks availability.",
      ("Compose", "Prometheus", "Grafana", "cAdvisor")),
     ("pihole", "Pi-hole", "Network DNS", "network", "pihole-dns",
      "My router distributes Pi-hole through DHCP. I monitor DNS lookups with Uptime Kuma, graph filtering in Grafana and schedule configuration backups with Ansible and systemd.",
      ("DNS", "Docker", "Ansible"))),
    (("domain", "Windows Server", "Domain controller", "windows", "enterprise-lab",
      "My Windows Server 2022 lab runs Active Directory and DNS. I use the domain to practice managing accounts and resolving names across virtual machines.",
      ("Hyper-V", "Active Directory", "DNS")),
     ("client", "Windows 11", "Domain client", "monitor", "enterprise-lab",
      "I joined this Windows 11 virtual machine to the lab domain. It gives me a client for testing sign-ins, name resolution and changes to Group Policy.",
      ("Windows 11", "Hyper-V", "Group Policy"))),
    (("labvm", "Ubuntu VM", "Kubernetes host", "cube", "container-delivery",
      "I test container deployments in an Ubuntu VM on Hyper-V. My Proxmox VM runs alongside it on the same Windows host.",
      ("Ubuntu", "Docker", "GitLab CI/CD")),
     ("minikube", "Minikube", "Local cluster", "cluster", "container-delivery",
      "I use Minikube for a local Kubernetes cluster. With kubectl I can inspect pods, check deployments and follow logs as I work through a release.",
      ("Kubernetes", "Minikube", "kubectl"))),
)

# Each slot has a title, a caption and fallback art. A matching screenshot
# in static/screenshots/<project>/ replaces the art at render time.
GALLERIES = {
    "proxmox-ve": [
        ("Proxmox installation", "I chose a 100 GiB virtual disk for the Proxmox VE installation inside Hyper-V.",
         (("windows", "Windows"), ("stack", "Hyper-V"), ("cube", "Proxmox VE"))),
        ("Proxmox resource usage", "The node used 1.56 GiB of RAM and 5.57 GiB of root storage when I checked it.",
         (("monitor", "Browser"), ("network", "Virtual switch"), ("server", "Proxmox VE"))),
        ("CPU and I/O delay", "I compared CPU usage and I/O delay in the Proxmox summary view.",
         (("cube", "VT-x"), ("stack", "kvm_intel"), ("check", "/dev/kvm"))),
    ],
    "pihole-dns": [
        ("Pi-hole setup", "Pi-hole loaded 85,917 domains before I sent the first DNS queries.",
         (("server", "Rocky Linux"), ("stack", "Docker"), ("network", "Pi-hole"))),
        ("Allowed lookup", "A Windows client queried Pi-hole directly and received public addresses for Google.",
         (("windows", "Windows"), ("network", "Pi-hole"), ("check", "Resolved"))),
        ("Blocked lookups", "Pi-hole returned null addresses for two advertising domains, covering IPv4 and IPv6 queries.",
         (("monitor", "Ad domains"), ("network", "Pi-hole"), ("pulse", "Blocked"))),
        ("Network rollout", "January 2, 2027 · Pi-hole recorded 5,099 queries from 14 active clients and blocked 257 queries (5.0%).",
         (("users", "14 clients"), ("network", "5,099 queries"), ("check", "257 blocked"))),
        ("Grafana DNS dashboard", "January 1, 2027 · I verified all ten panels, including query volume, blocked share and cache hits.",
         (("stack", "Exporter"), ("database", "Prometheus"), ("chart", "Grafana"))),
        ("Daily configuration backup", "A systemd timer runs my Ansible playbook at 3 AM. Both test archives passed ZIP checks. A restore test is still pending.",
         (("terminal", "Ansible"), ("database", "Teleporter"), ("check", "ZIP check"))),
    ],
    "operations-stack": [
        ("Linux monitoring dashboard", "I built a Flask dashboard to show host metrics from Prometheus alongside four service checks.",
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
