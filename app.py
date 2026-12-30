"""Sheen: personal engineering portfolio and field notes."""
import os
from showcase import LAB, gallery_for
from flask import Flask, abort, render_template
app = Flask(__name__)
app.jinja_env.globals.update(gallery_for=gallery_for)

PROJECTS = {
    "operations-stack": dict(title="Homelab Operations Stack", category="Observability", kind="ops", state="Built in lab", summary="A containerized monitoring environment for understanding Linux host performance and service availability.", tools=["Rocky Linux", "Docker Compose", "Prometheus", "Grafana"], problem="A growing set of self-hosted services needed centralized visibility and a repeatable way to manage the monitoring stack.", implementation=["Deployed monitoring containers on Rocky Linux.", "Configured Prometheus with node-exporter and cAdvisor for host and container metrics.", "Used Grafana dashboards and Uptime Kuma to explore resource usage and service health.", "Documented backups, configuration, and recovery procedures."], outcome="The lab established a repeatable monitoring baseline; host metrics were confirmed and Prometheus storage was limited to control disk usage.", next="Continue improving alerting and failure-recovery tests."),
    "enterprise-lab": dict(title="Enterprise Infrastructure Lab", category="Infrastructure", kind="infra", state="In progress", summary="A virtualized Windows Server environment for practicing directory services, DNS, and enterprise administration.", tools=["Windows Server 2022", "Active Directory", "Hyper-V", "DNS"], problem="Create an isolated environment for practicing enterprise identity, server administration, and domain-joined endpoints.", implementation=["Provisioned Windows Server 2022 and a Windows 11 client.", "Set up Active Directory and DNS and joined the client to the domain.", "Created a member-server VM and documented the lab design."], outcome="The domain and domain-joined client were functional in the lab.", next="Develop and test Group Policy, access controls, and service recovery."),
    "container-delivery": dict(title="Container Delivery Lab", category="DevOps", kind="delivery", state="Learning lab", summary="Exploring repeatable application delivery through container builds, a registry, and a local Kubernetes cluster.", tools=["Docker", "GitLab CI/CD", "Minikube", "kubectl"], problem="Move from manual application deployments toward repeatable, version-controlled releases.", implementation=["Built container images and used a container registry.", "Established a GitLab CI/CD workflow for lab work.", "Created a Rocky Linux Kubernetes lab using Minikube and kubectl."], outcome="Built a foundation for practicing container delivery and Kubernetes deployment.", next="Expand repeatable deployment, testing, and rollback workflows."),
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
    "backup-recovery": dict(title="Backup & Recovery Workflows", category="Infrastructure", kind="backup", state="Built in lab", summary="Repeatable operations for backing up lab configuration and practicing restoration.", tools=["Bash", "Docker Compose", "Hyper-V"], problem="Reduce the risk of losing configuration or virtual lab state during maintenance.", implementation=["Documented configuration and Compose backups.", "Worked with virtual disks and Hyper-V checkpoints.", "Practiced recovery and recorded the steps for future maintenance."], outcome="Established documented recovery procedures for the lab.", next="Repeat recovery drills and automate verification."),
}

NOTES = {
    "monitoring": dict(title="Building an observability baseline", topic="Monitoring", intro="What I learned from bringing Linux and container metrics into a single lab stack.", points=["Start with host and service visibility before adding more components.", "Use exporters for metrics and Grafana for exploration.", "Keep retention and disk constraints in mind.", "Document the configuration so the stack can be rebuilt."], project="operations-stack"),
    "directory": dict(title="Creating a Windows domain lab", topic="Infrastructure", intro="Practicing the fundamentals behind enterprise identity and managed endpoints.", points=["Establish name resolution and directory services before joining clients.", "Validate domain membership and record the lab topology.", "Keep the next changes focused on Group Policy and recovery."], project="enterprise-lab"),
    "delivery": dict(title="From a container image to a deployment", topic="DevOps", intro="Connecting source control, container builds, and a Kubernetes learning environment.", points=["Use clear commit messages to capture what changed and why.", "Keep container builds repeatable and configuration version-controlled.", "Test deployments in a local cluster before expanding the environment."], project="container-delivery"),
}

SKILLS = {
    "infrastructure":dict(title="Infrastructure", topics=["Active Directory", "Windows Server", "DNS/DHCP", "VMware & Hyper-V"], project="enterprise-lab"),
    "cloud-devops":dict(title="Cloud & DevOps", topics=["Docker", "CI/CD", "Minikube", "Infrastructure as Code (learning)"], project="container-delivery"),
    "linux-security":dict(title="Linux & Security", topics=["Rocky Linux", "SSH", "Monitoring", "Security baselines"], project="operations-stack"),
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
