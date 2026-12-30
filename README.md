# Tomori Moore’s engineering portfolio

[View the live portfolio](https://tomorimoore.vercel.app)

I use this Flask site to share my work in systems administration, cloud infrastructure and DevOps. The interactive lab walks through my monitoring stack, automation projects and recovery procedures.

## Start in VS Code on Windows

1. Install [Git](https://git-scm.com/downloads/win) and [uv](https://docs.astral.sh/uv/getting-started/installation/) if needed. For uv, run `winget install -e --id astral-sh.uv` in PowerShell. Restart VS Code after installing tools.
2. Press **Ctrl+Shift+P**, choose **Git: Clone**, and enter `https://github.com/Sheen357/tomori-moore-portfolio.git`. Sign in as **Sheen357** if prompted. Choose a parent folder and open the cloned project. If you already have a clone, open its root folder and pull the latest changes.
3. Press **Ctrl+Shift+B** to run **Preview portfolio**. The first run prepares Python 3.12 and Flask in the project's `.venv`. Open [the local preview](http://127.0.0.1:5000) when the terminal shows the address. Keep the terminal running while you edit.
4. Open `templates/index.html` for the homepage or `static/style.css` for styling. Save and refresh the browser to see your changes. Press **Ctrl+C** in the preview terminal to stop Flask.

Choose **Terminal → Run Task → Test portfolio** to run the same checks as GitHub Actions and Vercel. For breakpoints, stop the preview, install the recommended Microsoft Python and Python Debugger extensions, then press **F5** to start **Debug portfolio**. Stop debugging with **Shift+F5**.

## How changes go live

1. Create a branch for your edits. Run the site checks locally, then push the branch to GitHub.
2. Review the branch preview in Vercel. Check the pages you changed on both mobile and desktop.
3. Merge into `main` to update the live site. A direct push to `main` also starts a production build.

Vercel runs `python check_site.py` during the build. A failing test or an empty test suite stops the release, so the last successful version stays online. The build command is in `pyproject.toml`. Use the [deployment history](https://vercel.com/sheen12/snappy-magnolia-uns5q2p/deployments) to find the commit and logs for each release.

## Explore the lab

- Select **Lab** and pick any of the six systems to see its role, tools and related project.
- Choose a service in **System status**, then switch between the last hour and the last 24 hours. The chart uses sample data and never contacts the homelab.
- Enter `help` in the **Portfolio terminal** to see the available commands. Try `projects`, `status` or `gallery`. The Up and Down keys recall recent commands. Tab completes a unique match. Only the predefined portfolio commands run, entirely in the browser.
- Select **View gallery** on any project. Use the numbered buttons, Previous and Next, or the arrow keys. Press Escape to close.

## Add your screenshots

Each project has three slots. A slot shows its illustration or existing artwork until you add an image. Add just the images you have. Remove private details such as credentials, addresses and account names first.

1. Open the project folder under `static/screenshots/`. If Git omitted an empty folder, create it using the name in the table.
2. Name each screenshot `01`, `02` or `03` with a lowercase `.webp`, `.png`, `.jpg` or `.jpeg` extension. Keep one file per slot. For example, save a Grafana host dashboard as `static/screenshots/operations-stack/01.png`.
3. Reload the Flask page, or rebuild the offline preview with `python build_preview.py`. For static hosting, run `python build_static.py` and redeploy the new output.

| Folder | 01 | 02 | 03 |
| --- | --- | --- | --- |
| `operations-stack` | Host metrics | Container monitoring | Service checks |
| `enterprise-lab` | Virtual machines | Domain services | Domain join |
| `container-delivery` | Pipeline | Image packaging | Cluster inspection |
| `mori-gaming-today` | Channel banner | Meet MO-X | Game news |
| `backup-recovery` | Configuration backups | Disk maintenance | Recovery checks |

To change a title or caption, edit its entry in `GALLERIES` in `showcase.py`. If you remove a screenshot, the original graphic returns the next time you render the page. Remove any outdated images from the hosting output before redeploying.

## Development project

Select **Development** under **Projects**. The Mori Gaming Today banner opens an interactive copy of the gaming site. The title opens the case study. The demo at `static/mori-gaming-today.html` uses saved videos and game news. Playing YouTube videos, loading their thumbnails and opening external links require internet access.

The gaming site's Node.js feed service belongs to the separate Mori Gaming Today project. This portfolio serves the saved demo without running that service. Replace the demo file with a newer export to refresh the preview.

## Local development

Use Python 3.12 and [uv](https://docs.astral.sh/uv/). From the repository root, run the same checks as the build, then start Flask.

```sh
uv sync --locked
uv run --locked python check_site.py
uv run --locked python app.py
```

Open [the local site](http://127.0.0.1:5000). If you use pip, activate a Python 3.12 virtual environment and run `python -m pip install -r requirements.txt`, then `python check_site.py` and `python app.py`. Update `uv.lock` with `uv lock` when changing dependencies in `pyproject.toml`.

## Editing the portfolio

- The profile photo beside Tomori’s name uses `static/tomori-moore.webp`. The `.profile-photo img` rule in `static/style.css` frames the face inside the circle. The original photo remains intact in the site files.
- Edit the biography and the two visible words in `templates/index.html`. Keep the heading’s accessible label in sync with those words.
- The palette is defined in the first block of `static/style.css`. The typing effect and project filters are in `static/site.js`. Adjust `holdMs` to change how long the full title stays visible.
- Edit the lab descriptions in `showcase.py`. The map, dashboard, terminal and gallery interactions are in `static/lab.js` with styles in `static/lab.css`.
- Edit project and journal entries and skills in `app.py`. The lab artwork and architecture diagrams are illustrative. The portfolio displays no live monitoring data.
- The GitHub link defaults to https://github.com/Sheen357. Override it with `SHEEN_GITHUB_URL` or set `SHEEN_LINKEDIN_URL` to add LinkedIn. Use the full HTTPS profile URL. Only configured profile links are shown.
- The small toolkit font is a subset of Devicon. Its license is in `static/devicon-LICENSE.txt`.

## Offline copies

Run `uv run --locked python build_preview.py` and open `preview/index.html`. Keep the `static/` directory alongside `preview/` so the images and gaming demo work from disk. To export the full site for a static server, run `uv run --locked python build_static.py` and serve `dist/` at the root. Both generated directories stay out of Git and Vercel.
