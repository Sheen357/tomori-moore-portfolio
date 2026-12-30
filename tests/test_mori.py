from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from app import app, PROJECTS, NOTES, SKILLS
from build_static import export


class MoriProjectTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_only_development_project(self):
        development = [k for k, v in PROJECTS.items() if v["category"] == "Development"]
        self.assertEqual(development, ["mori-gaming-today"])
        home = self.client.get("/").get_data(as_text=True)
        self.assertEqual(home.count('data-category="Development"'), 1)
        self.assertIn('href="/projects/mori-gaming-today/"', home)
        self.assertIn('href="/static/mori-gaming-today.html"', home)
        self.assertNotIn("Sheen Website Project", home)
        self.assertNotIn("/projects/sheen/", home)

    def test_case_study_and_preview(self):
        detail = self.client.get("/projects/mori-gaming-today/").get_data(as_text=True)
        for text in ("Mori Gaming Today", "Node.js", "Vercel Functions",
                     'href="/static/mori-gaming-today.html"', "saved videos"):
            self.assertIn(text, detail)
        with self.client.get("/static/mori-gaming-today.html") as demo:
            self.assertEqual(demo.status_code, 200)
            self.assertEqual(demo.mimetype, 'text/html')
            self.assertIn(b'Mori Gaming Today', demo.data)
            self.assertIn(b'id="news"', demo.data)
            self.assertIn(b'id="reviews"', demo.data)

    def test_related_projects_resolve(self):
        for item in (*SKILLS.values(), *NOTES.values()):
            self.assertIn(item["project"], PROJECTS)
        self.assertIn(b'/projects/mori-gaming-today/', self.client.get('/skills/automation/').data)

    def test_static_export(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            export(root)
            self.assertTrue((root / "projects/mori-gaming-today/index.html").is_file())
            self.assertFalse((root / "projects/sheen/index.html").exists())
            for name in ("mori-gaming-today.html", "mori-banner.webp", "mori-mox.webp"):
                self.assertEqual((root / "static" / name).read_bytes(),
                                 (Path(app.static_folder) / name).read_bytes())
