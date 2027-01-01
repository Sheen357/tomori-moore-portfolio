# Tomori Moore | Systems Administration & DevOps

[Live portfolio](https://tomorimoore.vercel.app/) · [Interactive homelab](https://tomorimoore.vercel.app/#homelab) · [Selected commits](https://tomorimoore.vercel.app/#commits)

I built this portfolio with Python and Flask to document how I build, monitor and troubleshoot Windows and Linux infrastructure. Each case study covers a problem I encountered, the changes I made and how I checked the result.

## Featured projects

| Project | What I built and verified |
| --- | --- |
| [Proxmox VE on Hyper-V](https://tomorimoore.vercel.app/projects/proxmox-ve/) | Provisioned a Hyper-V VM with PowerShell, installed Proxmox VE and verified that Linux could access Intel VT-x and KVM. |
| [Pi-hole DNS filtering](https://tomorimoore.vercel.app/projects/pihole-dns/) | Deployed Pi-hole with Docker Compose on Rocky Linux. Direct DNS tests from Windows resolved a public site and blocked two advertising domains without changing the router’s DNS settings. |
| [Homelab operations](https://tomorimoore.vercel.app/projects/operations-stack/) | Migrated a Flask dashboard to a physical Rocky Linux host and confirmed that Prometheus could collect metrics from Node Exporter, cAdvisor and Prometheus itself. |
| [Container delivery](https://tomorimoore.vercel.app/projects/container-delivery/) | Built a GitLab CI pipeline for container images and tested Kubernetes deployments with Minikube and kubectl. |

[Explore all seven projects](https://tomorimoore.vercel.app/#projects), including Active Directory, backup and recovery, and Mori Gaming Today.

## Explore the code

This repository contains the portfolio application. The [homelab operations repository](https://github.com/Sheen357/homelab-operations-stack) contains the monitoring stack, Flask dashboard and CI configuration.

- [Flask routes and case studies](app.py) define the projects, skills and engineering notes.
- [Lab data and galleries](showcase.py) connect each system to its role, tools and project.
- [Browser interactions](static/lab.js) power the lab map, charts, galleries and simulated terminal. Try `help` or `status` in the [terminal](https://tomorimoore.vercel.app/#terminal).
- [Featured commits](templates/_commits.html) link directly to the code changes behind the monitoring stack.

The public charts use sample data. Terminal commands run in the browser and have no access to my private network.

## Run locally

Use Python 3.12 and [uv](https://docs.astral.sh/uv/). From the repository root, run the following commands.

```sh
uv sync --locked
uv run --locked python check_site.py
uv run --locked python app.py
```

Open [localhost:5000](http://127.0.0.1:5000/). Press **Ctrl+C** to stop the development server.

## Testing and deployment

[GitHub Actions](.github/workflows/portfolio.yml) runs the [test suite](tests/) on pushes and pull requests targeting `main`. Vercel runs the same [test runner](check_site.py) before deploying the Flask application. A failed test or an empty suite stops the build.

<details>
<summary>Portfolio configuration</summary>

- Set `SHEEN_LINKEDIN_URL` to display a LinkedIn profile. Set `SHEEN_GITHUB_URL` to override the default GitHub profile.
- Add redacted screenshots under `static/screenshots/<project-slug>/` using filenames such as `01.webp`, `02.png` or `03.jpg`. Each gallery falls back to illustrations or artwork when screenshots are absent.
- Run `uv run --locked python build_preview.py` for a local preview or `uv run --locked python build_static.py` to export the site to `dist/`.
- The toolkit icons use a subset of [Devicon](static/devicon-LICENSE.txt).

</details>
