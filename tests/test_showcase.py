from html import unescape
from pathlib import Path
from shutil import copyfile
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from app import PROJECTS, app
from showcase import GALLERIES, LAB, gallery_for


class ShowcaseTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def page(self, path="/"):
        response = self.client.get(path)
        self.assertEqual(response.status_code, 200)
        return unescape(response.get_data(as_text=True))

    def test_map_points_to_unique_details_and_projects(self):
        home = self.page()
        self.assertEqual(home.count('data-node="'), 7)
        self.assertIn('data-node="pihole"', home)
        for branch in LAB:
            for key, name, role, symbol, project, description, tools in branch:
                with self.subTest(key=key):
                    self.assertEqual(home.count(f'data-node="{key}"'), 1)
                    self.assertIn(f'aria-controls="node-{key}"', home)
                    self.assertEqual(home.count(f'id="node-{key}"'), 1)
                    self.assertIn(description, home)
                    self.assertIn(project, PROJECTS)
                    self.assertIn(f'href="/projects/{project}/"', home)

    def test_snapshot_dashboard_and_portfolio_commands(self):
        home = self.page()
        self.assertNotIn("Demo data", home)
        self.assertIn('datetime="2027-01-01"', home)
        for slug, index in (("operations-stack", 0), ("proxmox-ve", 1), ("pihole-dns", 3)):
            self.assertIn(f'data-gallery="{slug}" data-frame="{index}"', home)
            self.assertEqual(gallery_for(slug)[index]["label"], "Screenshot")
        for value in ("7.6%", "42.6%", "21.0%", "1.31%", "40.94%", "15.91%"):
            self.assertIn(value, home)
        self.assertIn('id="shell-entry"', home)
        self.assertIn('id="shell-log"', home)
        for command in ("whoami", "skills", "projects", "homelab", "status", "gallery", "clear"):
            self.assertIn(f'data-cmd="{command}"', home)

    def test_project_galleries(self):
        home = self.page()
        self.assertEqual(set(GALLERIES), set(PROJECTS))
        self.assertEqual(home.count('class="album-tile"'), 3 * len(PROJECTS) + 3)
        self.assertEqual(home.count('id="gallery-viewer"'), 1)
        for slug in PROJECTS:
            with self.subTest(slug=slug):
                self.assertIn(f'data-gallery="{slug}"', home)
                self.assertIn(f'data-frames="{slug}"', home)
                detail = self.page(f"/projects/{slug}/")
                self.assertIn(f'data-album="{slug}"', detail)
                self.assertEqual(detail.count('data-frame="'), 6 if slug == "pihole-dns" else 3)
                self.assertEqual(detail.count('id="gallery-viewer"'), 1)
                for title, caption, art in GALLERIES[slug]:
                    self.assertIn(f'data-title="{title}"', detail)
                    self.assertIn(f'data-caption="{caption}"', home)

    def test_screenshot_replaces_only_its_own_slot(self):
        with TemporaryDirectory() as tmp, patch("showcase.SCREENSHOTS", Path(tmp)):
            slug = "operations-stack"
            before = gallery_for(slug)
            self.assertEqual(before[1]["label"], "Illustration")
            self.assertEqual(gallery_for("mori-gaming-today")[0]["label"], "Artwork")
            image = Path(tmp) / slug / "02.webp"
            image.parent.mkdir()
            copyfile(Path(app.static_folder) / "mori-banner.webp", image)
            after = gallery_for(slug)
            self.assertEqual(before[::2], after[::2])
            self.assertEqual(after[1]["label"], "Screenshot")
            for route in ("/", f"/projects/{slug}/"):
                self.assertIn(f'src="/static/screenshots/{slug}/02.webp"', self.page(route))
            image.unlink()
            self.assertEqual(gallery_for(slug), before)
