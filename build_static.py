"""Export the rendered portfolio for a static host, with working detail pages."""
from pathlib import Path
import shutil
import sys

from app import app, PROJECTS, NOTES, SKILLS


def export(output):
    output.mkdir(exist_ok=True, parents=True)
    shutil.copytree(Path(app.static_folder), output / 'static', dirs_exist_ok=True)
    pages = ["/"]
    for prefix, collection in (("projects", PROJECTS), ("skills", SKILLS), ("journal", NOTES)):
        pages.extend(f"/{prefix}/{slug}/" for slug in collection)
    with app.test_client() as client:
        for route in pages:
            page = client.get(route)
            if page.status_code != 200:
                raise RuntimeError(f"Render failed for {route}")
            dest = output / route.strip("/") / "index.html"
            dest.parent.mkdir(exist_ok=True, parents=True)
            dest.write_bytes(page.data)
    print(f"Wrote {len(pages)} pages to {output}")


if __name__ == "__main__":
    export(Path(sys.argv[1]) if len(sys.argv) > 1 else Path("dist"))
