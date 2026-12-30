from html import unescape
import unittest
from app import app, PROJECTS, NOTES, SKILLS

class TestSite(unittest.TestCase):
    def setUp(self): self.client = app.test_client()
    def test_home(self):
        r=self.client.get("/")
        self.assertEqual(r.status_code, 200)
        self.assertIn(b"Tomori Moore",r.data)
        self.assertIn(b'id="journal"',r.data)
    def test_projects(self):
        for slug, project in PROJECTS.items():
            with self.subTest(slug=slug):
                r=self.client.get(f"/projects/{slug}/")
                self.assertEqual(r.status_code,200)
                self.assertIn(project["title"],unescape(r.get_data(as_text=True)))
    def test_notes(self):
        for slug in NOTES: self.assertEqual(self.client.get(f"/journal/{slug}/").status_code,200)
    def test_skills(self):
        for slug in SKILLS: self.assertEqual(self.client.get(f"/skills/{slug}/").status_code,200)
    def test_health(self): self.assertEqual(self.client.get("/health").json,{"status":"ok"})
    def test_404(self):
        for p in ["projects","journal","skills"]: self.assertEqual(self.client.get(f"/{p}/bad/").status_code,404)
if __name__=="__main__": unittest.main()
