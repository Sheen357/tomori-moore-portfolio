"""Sheen: personal engineering portfolio and field notes."""
import os
from showcase import LAB, gallery_for
from flask import Flask, abort, render_template
app = Flask(__name__)
app.jinja_env.globals.update(gallery_for=gallery_for)

PROJECTS = {
    "proxmox-ve": dict(
        title="Proxmox VE on Hyper-V", category="Infrastructure", kind="pve", state="Installed",
        summary="I installed Proxmox VE inside a Hyper-V virtual machine and verified that Linux could access Intel VT-x and KVM.",
        tools=["Proxmox VE", "Hyper-V", "PowerShell", "KVM"],
        problem="I wanted to practice managing a hypervisor while keeping my Windows workstation and existing lab VMs available.",
        implementation=[
            "Used PowerShell to create a Generation 2 VM with four virtual CPUs, 4 GB of memory and a 100 GB dynamically expanding disk.",
            "Exposed the processor’s virtualization extensions to the VM and connected it to an external virtual switch.",
            "Installed Proxmox VE 9, configured a stable management address and switched the lab to the no-subscription repositories.",
            "After rebooting, checked for failed system services, the kvm_intel module and the /dev/kvm device.",
        ],
        outcome="The management console was reachable, the package refresh succeeded and Linux reported zero failed services. These checks confirmed KVM availability inside the VM.",
        next="Boot a Linux guest inside Proxmox, verify network access and test a restore from backup.",
    ),
    "pihole-dns": dict(
        title="Pi-hole DNS Filtering", category="Infrastructure", kind="dns", state="Deployed",
        summary="I rolled out DNS filtering across my home network, built a 10-panel Grafana dashboard and automated Pi-hole configuration backups with Ansible.",
        tools=["Rocky Linux 9", "Docker Compose", "Pi-hole", "Prometheus", "Grafana", "Ansible"],
        problem="A successful lookup on one PC told me the resolver worked. Before changing DNS for the household, I wanted to know when lookups failed, how much traffic Pi-hole blocked and whether I could back up the configuration without interrupting service.",
        implementation=[
            "I ran Pi-hole in Docker on an always-on Rocky Linux host. From Windows, I confirmed that a public site resolved and two advertising domains were blocked.",
            "I used Uptime Kuma to test a DNS lookup every minute. When the metrics exporter returned HTTP 401, I tested the Pi-hole API directly, replaced the rejected app password and verified the new one before reconnecting the exporter.",
            "I added the exporter as the fourth Prometheus target. Grafana charts query volume, blocking and cache hits from samples collected every 30 seconds.",
            "I reserved the server’s address and configured the router to distribute Pi-hole through DHCP. A Windows lookup confirmed that the client was using Pi-hole by default.",
            "I wrote an Ansible playbook to export Pi-hole settings with Teleporter and check the ZIP for errors. I tested the systemd service, reviewed its journal and scheduled it for 3 AM daily.",
        ],
        outcome="On January 2, 2027, Pi-hole showed 14 active clients and 257 blocked queries out of 5,099. Both the manual playbook run and the systemd service test produced archives that passed integrity checks.",
        next="Test an archive restore in an isolated instance and plan a second resolver for maintenance windows.",
    ),
    "operations-stack": dict(
        title="Homelab Operations Stack", category="Observability", kind="ops", state="Migrated",
        summary="I moved my Flask dashboard from a Hyper-V VM to a physical Rocky Linux server and added Pi-hole monitoring alongside host and container metrics.",
        tools=["Rocky Linux", "Docker", "Flask", "Prometheus", "Grafana"],
        problem="Two machines ran overlapping monitoring services. I wanted to keep the dashboard available while maintaining my Windows host.",
        implementation=[
            "Compared the two Docker deployments and backed up the physical server’s configuration and three data volumes.",
            "Transferred the Flask source, updated the service links and rebuilt the dashboard image on Rocky Linux.",
            "Connected the dashboard to the monitoring network so it could query Prometheus by service name.",
        ],
        outcome="The migrated dashboard displayed CPU, memory and disk use. I verified four healthy Prometheus targets across Node Exporter, cAdvisor, Prometheus and the Pi-hole exporter.",
        next="Replace the dashboard’s fixed online label with a live health check and test the stack with the old VM offline.",
    ),
    "enterprise-lab": dict(title="Enterprise Infrastructure Lab", category="Infrastructure", kind="infra", state="In progress", summary="A virtualized Windows Server environment for practicing directory services, DNS, and enterprise administration.", tools=["Windows Server 2022", "Active Directory", "Hyper-V", "DNS"], problem="Create an isolated environment for practicing enterprise identity, server administration, and domain-joined endpoints.", implementation=["Provisioned Windows Server 2022 and a Windows 11 client.", "Set up Active Directory and DNS and joined the client to the domain.", "Created a member-server VM and documented the lab design."], outcome="The domain and domain-joined client were functional in the lab.", next="Develop and test Group Policy, access controls, and service recovery."),
    "container-delivery": dict(title="Container Delivery Lab", category="DevOps", kind="delivery", state="Learning lab", summary="Exploring repeatable application delivery through container builds, a registry, and a local Kubernetes cluster.", tools=["Docker", "GitLab CI/CD", "Minikube", "kubectl"], problem="Move from manual application deployments toward repeatable, version-controlled releases.", implementation=["Built container images and used a container registry.", "Established a GitLab CI/CD workflow for lab work.", "Created a local Kubernetes lab using Minikube and kubectl."], outcome="Built a foundation for practicing container delivery and Kubernetes deployment.", next="Expand repeatable deployment, testing, and rollback workflows."),
    "mori-gaming-today": dict(
        title="Mori Gaming Today", category="Development", kind="mori",
        state="Tested locally", preview="mori-gaming-today.html",
        summary="I built a site for my gaming channel where viewers can watch videos, find my reviews and filter news by game.",
        tools=["HTML/CSS", "JavaScript", "Node.js", "Vercel Functions"],
        problem="I wanted viewers to find my latest videos and patch notes for the games I play in one place. If one studio’s news feed goes down, the rest of the site should still work.",
        implementation=[
            "Built a responsive video gallery, a featured podcast section and filters for Star Citizen, Satisfactory, No Man’s Sky and Wardogs.",
            "Wrote a Node.js function that requests YouTube and four game feeds in parallel, checks the links and caches each source for 15 minutes.",
            "Saved a dated copy of the content with each build so the page can load before the feeds respond.",
        ],
        outcome="When I simulated a No Man’s Sky feed outage, the other three games still showed news. A separate test confirmed that a failed refresh preserves the last update and its original date.",
        next="Add a direct link to my Vice: Magic City Mayhem podcast episode and test feed updates on Vercel.",
    ),
    "backup-recovery": dict(title="Backup & Recovery Workflows", category="Infrastructure", kind="backup", state="Built in lab", summary="I wrote an Ansible playbook to export and check Pi-hole settings while DNS stays online. A systemd timer schedules the job daily.", tools=["Ansible", "systemd", "Bash", "Docker Compose", "Hyper-V"], problem="Reduce the risk of losing configuration or virtual lab state during maintenance.", implementation=["Archived the Compose configuration and stopped Grafana, Prometheus and Uptime Kuma before backing up their Docker volumes.", "Worked with virtual disks and Hyper-V checkpoints.", "Ran a Pi-hole Teleporter export through Ansible, tested the systemd service and confirmed both ZIP archives passed integrity checks."], outcome="I verified the compressed volume archive with gzip and restarted the monitoring services. A full restore of this archive is still pending.", next="Test a Pi-hole restore in isolation and document the recovery procedure."),
}

NOTES = {
    "pihole-exporter": dict(
        title="Why a running exporter returned no DNS metrics",
        topic="Troubleshooting",
        intro="Prometheus could reach the container, but the exporter returned no Pi-hole data. I traced the missing metrics to a rejected application password.",
        points=[
            "I requested metrics from inside the Prometheus container. The exporter logged HTTP 401 when it called Pi-hole, which narrowed the problem to API authentication.",
            "I tested the application password directly against the API. It matched the value in the exporter, but Pi-hole rejected both. Changing the Docker network would not have fixed the failure.",
            "I enabled a new application password and confirmed a successful API response before recreating only the exporter. Then I checked for real DNS query counts and verified the charts in Grafana.",
        ], project="pihole-dns"),

    "monitoring": dict(title="Building an observability baseline", topic="Monitoring", intro="What I learned from bringing Linux and container metrics into a single lab stack.", points=["Start with host and service visibility before adding more components.", "Use exporters for metrics and Grafana for exploration.", "Keep retention and disk constraints in mind.", "Document the configuration so the stack can be rebuilt."], project="operations-stack"),
    "directory": dict(title="Creating a Windows domain lab", topic="Infrastructure", intro="Practicing the fundamentals behind enterprise identity and managed endpoints.", points=["Establish name resolution and directory services before joining clients.", "Validate domain membership and record the lab topology.", "Keep the next changes focused on Group Policy and recovery."], project="enterprise-lab"),
    "delivery": dict(title="From a container image to a deployment", topic="DevOps", intro="Connecting source control, container builds, and a Kubernetes learning environment.", points=["Use clear commit messages to capture what changed and why.", "Keep container builds repeatable and configuration version-controlled.", "Test deployments in a local cluster before expanding the environment."], project="container-delivery"),
}

SKILLS = {
    "infrastructure":dict(title="Infrastructure", topics=["Active Directory", "Windows Server", "DNS/DHCP", "VMware & Hyper-V", "Proxmox VE"], project="enterprise-lab"),
    "cloud-devops":dict(title="Cloud & DevOps", topics=["Docker", "CI/CD", "Minikube", "Infrastructure as Code (learning)"], project="container-delivery"),
    "linux-security":dict(title="Linux & Security", topics=["Rocky Linux", "SSH", "Monitoring", "Pi-hole DNS filtering"], project="operations-stack"),
    "automation":dict(title="Automation", topics=["PowerShell", "Bash", "Python (learning)", "Ansible", "systemd timers"], project="backup-recovery"),
}

def socials():
    return {
        "github": os.environ.get("SHEEN_GITHUB_URL") or "https://github.com/Sheen357",
        "linkedin": os.environ.get("SHEEN_LINKEDIN_URL"),
    }

@app.route("/")
def home():
    return render_template("index.html", projects=PROJECTS, lab=LAB, notes=NOTES, skills=SKILLS, socials=socials())
@app.route("/projects/<slug>/")
def project_page(slug):
    if slug not in PROJECTS: abort(404)
    return render_template("project.html", project=PROJECTS[slug], slug=slug)
@app.route("/journal/<slug>/")
def note_page(slug):
    if slug not in NOTES: abort(404)
    return render_template("note.html", note=NOTES[slug])
@app.route("/skills/<slug>/")
def skill_page(slug):
    if slug not in SKILLS: abort(404)
    return render_template("skill.html", skill=SKILLS[slug])
@app.route("/health")
def health():
    return {"status":"ok"}
if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1")
