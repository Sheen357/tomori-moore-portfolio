# Personal Website

[Visit my website](https://tomorimoore.vercel.app/) · [Explore my homelab](https://tomorimoore.vercel.app/#homelab) · [Source code](https://tomorimoore.vercel.app/#commits)

I built this personal website to showcase my work in systems administration and DevOps. It’s where I share the infrastructure I’ve built, the problems I’ve solved, and what I’ve learned along the way.

I developed the site with Python and Flask and deployed it on Vercel. I added an interactive homelab map so visitors can see how my systems fit together. The project galleries and GitHub links show the work behind each build.

## Selected projects

- **[Homelab monitoring](https://tomorimoore.vercel.app/projects/operations-stack/)** — I moved my Flask dashboard from a virtual machine to a physical Rocky Linux server and verified that Prometheus was collecting host and container metrics.
- **[Proxmox VE on Hyper-V](https://tomorimoore.vercel.app/projects/proxmox-ve/)** — I used PowerShell to create a Hyper-V virtual machine, installed Proxmox VE, and verified that the VM could access Intel VT-x and KVM.
- **[Pi-hole DNS filtering](https://tomorimoore.vercel.app/projects/pihole-dns/)** — I tested Pi-hole from Windows, then configured DHCP to distribute it across my home network. The rollout snapshot showed 14 active clients. I monitor DNS lookups with Uptime Kuma and chart queries, blocking and cache hits in Grafana.
- **[Automated backups](https://tomorimoore.vercel.app/projects/backup-recovery/)** — I wrote an Ansible playbook to export Pi-hole settings and verify each ZIP. I tested it manually and through systemd before enabling a daily timer.
- **[Container delivery](https://tomorimoore.vercel.app/projects/container-delivery/)** — I built a GitLab CI pipeline to package and publish container images, then tested Kubernetes deployments with Minikube and kubectl.

As I work toward cloud engineering, I’m using my homelab to practice automating deployments, monitoring services, and recovering from failures. I document that work in my [engineering journal](https://tomorimoore.vercel.app/#journal) and [homelab repository](https://github.com/Sheen357/homelab-operations-stack).
