import os
import re
import unittest
from html import unescape
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from app import app
from build_static import export


class ProfileTests(unittest.TestCase):
    def home(self):
        return app.test_client().get("/").get_data(as_text=True)

    def test_personalized_headline(self):
        markup = self.home()
        self.assertIn('aria-label="DevOps Engineer"', markup)
        self.assertNotIn('data-headlines', markup)
        visible = re.findall(r'class="typed-line" aria-hidden="true">([^<]*)<', markup)
        self.assertEqual(visible, ["DevOps", "Engineer"])
        self.assertIn('name="theme-color" content="#081225"', markup)
        self.assertNotIn('motion-toggle', markup)
        self.assertNotIn('Pause headline animation', markup)
        self.assertNotIn('Play headline animation', markup)
        self.assertIn("Hi, I’m <strong>Tomori Moore</strong>", markup)
        self.assertIn("Rocky Linux", markup)

    @patch.dict(os.environ, {"SHEEN_GITHUB_URL": "", "SHEEN_LINKEDIN_URL": ""})
    def test_social_defaults(self):
        html = self.home()
        self.assertIn('href="https://github.com/Sheen357"', html)
        self.assertNotIn("Link not configured", html)

    @patch.dict(os.environ, {"SHEEN_LINKEDIN_URL": "https://linkedin.com/in/example"})
    def test_configured_linkedin(self):
        self.assertIn('href="https://linkedin.com/in/example"', self.home())

    def test_production_analytics(self):
        script = b'src="/_vercel/insights/script.js"'
        client = app.test_client()
        for path in ("/", "/projects/proxmox-ve/"):
            live = client.get(path, base_url="https://tomorimoore.vercel.app")
            self.assertEqual(live.data.count(script), 1)
            self.assertNotIn(script, client.get(path).data)

    def test_static_links(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            export(root)
            self.assertTrue((root / "static/tools.woff").is_file())
            for file in root.rglob("*.html"):
                html = file.read_text(encoding="utf-8")
                for link in re.findall(r'(?:href|src)="(/[^"]*)"', html):
                    path = unescape(link).split("#")[0].strip("/")
                    asset = root / path
                    if asset.is_dir():
                        asset /= "index.html"
                    self.assertTrue(asset.is_file(), f"Missing {link} on {file}")

