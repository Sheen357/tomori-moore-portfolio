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
        title="Pi-hole DNS Filtering", category="Infrastructure", kind="dns", state="Tested",
        summary="I deployed Pi-hole on Rocky Linux and tested three DNS lookups from Windows. A public site resolved and both advertising domains were blocked.",
        tools=["Pi-hole", "Docker Compose", "Rocky Linux", "DNS"],
        problem="I wanted to test DNS filtering without changing how other devices on the network reached the internet.",
        implementation=[
            "Chose an always-on physical host so workstation restarts would leave the DNS service running.",
            "Created a separate Docker Compose project with persistent storage, Cloudflare upstream resolvers and DHCP disabled.",
            "Directed individual nslookup requests to Pi-hole from Windows, leaving the router’s DNS settings unchanged.",
        ],
        outcome="Google returned public IPv4 and IPv6 addresses. Both DoubleClick queries returned the blocking addresses 0.0.0.0 and ::. The test covered these three lookups only.",
        next="Use Pi-hole as the default resolver on one PC and check the query log for false positives before expanding coverage.",
    ),
    "operations-stack": dict(
        title="Homelab Operations Stack", category="Observability", kind="ops", state="Migrated",
        summary="I moved my Flask dashboard from a Hyper-V VM to a physical Rocky Linux server and verified all three Prometheus targets.",
        tools=["Rocky Linux", "Docker", "Flask", "Prometheus", "Grafana"],
        problem="Two machines ran overlapping monitoring services. I wanted to keep the dashboard available while maintaining my Windows host.",
        implementation=[
            "Compared the two Docker deployments and backed up the physical server’s configuration and three data volumes.",
            "Transferred the Flask source, updated the service links and rebuilt the dashboard image on Rocky Linux.",
            "Connected the dashboard to the monitoring network so it could query Prometheus by service name.",
        ],
        outcome="The migrated dashboard displayed CPU, memory and disk use. Prometheus reported successful scrapes for Node Exporter, cAdvisor and Prometheus itself.",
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
    "backup-recovery": dict(title="Backup & Recovery Workflows", category="Infrastructure", kind="backup", state="Built in lab", summary="Repeatable operations for backing up lab configuration and practicing restoration.", tools=["Bash", "Docker Compose", "Hyper-V"], problem="Reduce the risk of losing configuration or virtual lab state during maintenance.", implementation=["Archived the Compose configuration and stopped Grafana, Prometheus and Uptime Kuma before backing up their Docker volumes.", "Worked with virtual disks and Hyper-V checkpoints.", "Practiced recovery and recorded the steps for future maintenance."], outcome="I verified the compressed volume archive with gzip and restarted the monitoring services. A full restore of this archive is still pending.", next="Repeat recovery drills and automate verification."),
}

NOTES = {
    "monitoring": dict(title="Building an observability baseline", topic="Monitoring", intro="What I learned from bringing Linux and container metrics into a single lab stack.", points=["Start with host and service visibility before adding more components.", "Use exporters for metrics and Grafana for exploration.", "Keep retention and disk constraints in mind.", "Document the configuration so the stack can be rebuilt."], project="operations-stack"),
    "directory": dict(title="Creating a Windows domain lab", topic="Infrastructure", intro="Practicing the fundamentals behind enterprise identity and managed endpoints.", points=["Establish name resolution and directory services before joining clients.", "Validate domain membership and record the lab topology.", "Keep the next changes focused on Group Policy and recovery."], project="enterprise-lab"),
    "delivery": dict(title="From a container image to a deployment", topic="DevOps", intro="Connecting source control, container builds, and a Kubernetes learning environment.", points=["Use clear commit messages to capture what changed and why.", "Keep container builds repeatable and configuration version-controlled.", "Test deployments in a local cluster before expanding the environment."], project="container-delivery"),
}

SKILLS = {
    "infrastructure":dict(title="Infrastructure", topics=["Active Directory", "Windows Server", "DNS/DHCP", "VMware & Hyper-V", "Proxmox VE"], project="enterprise-lab"),
    "cloud-devops":dict(title="Cloud & DevOps", topics=["Docker", "CI/CD", "Minikube", "Infrastructure as Code (learning)"], project="container-delivery"),
    "linux-security":dict(title="Linux & Security", topics=["Rocky Linux", "SSH", "Monitoring", "Pi-hole DNS filtering"], project="operations-stack"),
    "automation":dict(title="Automation", topics=["PowerShell", "Bash", "Python (learning)", "Repeatable workflows"], project="mori-gaming-today"),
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
