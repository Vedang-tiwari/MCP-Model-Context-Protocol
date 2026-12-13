"""Unit tests for multi-resume role mapping, uploads, and automated routing."""
import sys
import os
sys.path.insert(0, os.path.abspath("."))
import unittest
from pathlib import Path
import tempfile
import json

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

from starlette.testclient import TestClient

from core.models import JobListing, ApplicationStatus
from core.profile_manager import ProfileManager
from web.server import app


class TestMultiResumeRouting(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)
        self.temp_dir = tempfile.TemporaryDirectory()
        temp_root = Path(self.temp_dir.name)

        # Create isolated test profile & dummy PDF fixtures so test works cleanly with zero repo PDFs
        res_dir = temp_root / "resumes"
        res_dir.mkdir(parents=True, exist_ok=True)
        ai_pdf = res_dir / "resume_ai_engineer.pdf"
        swe_pdf = res_dir / "resume_swe.pdf"
        fde_pdf = res_dir / "resume_fde.pdf"
        for pdf in (ai_pdf, swe_pdf, fde_pdf):
            pdf.write_bytes(b"%PDF-1.4 Test Resume")

        example_profile = Path("config/candidate_profile.example.json")
        profile_data = json.loads(example_profile.read_text(encoding="utf-8"))
        profile_data["resume_file_path"] = str(swe_pdf)
        profile_data["role_resumes"] = [
            {"id": "res_ai", "role_pattern": "AI Engineer", "file_path": str(ai_pdf), "file_name": ai_pdf.name, "is_default": False},
            {"id": "res_swe", "role_pattern": "SWE", "file_path": str(swe_pdf), "file_name": swe_pdf.name, "is_default": True},
            {"id": "res_fde", "role_pattern": "FDE", "file_path": str(fde_pdf), "file_name": fde_pdf.name, "is_default": False},
        ]
        temp_profile_path = temp_root / "candidate_profile.json"
        temp_profile_path.write_text(json.dumps(profile_data), encoding="utf-8")

        temp_prefs_path = temp_root / "search_preferences.json"
        example_prefs = Path("config/search_preferences.example.json")
        temp_prefs_path.write_text(example_prefs.read_text(encoding="utf-8"), encoding="utf-8")

        self.profile_mgr = ProfileManager(profile_path=temp_profile_path, prefs_path=temp_prefs_path)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_role_based_resume_selection(self):
        # AI job
        ai_job = JobListing(
            id="job_ai_1",
            platform="greenhouse",
            title="Senior Generative AI & LLM Engineer",
            company="Anthropic",
            location="Remote",
            url="https://boards.greenhouse.io/anthropic/jobs/1"
        )
        ai_resume = self.profile_mgr.get_resume_for_job(ai_job)
        self.assertIsNotNone(ai_resume)
        self.assertIn("ai", ai_resume.name.lower())

        # SWE job
        swe_job = JobListing(
            id="job_swe_1",
            platform="lever",
            title="Staff Software Development Engineer (SWE)",
            company="Stripe",
            location="Remote",
            url="https://jobs.lever.co/stripe/1"
        )
        swe_resume = self.profile_mgr.get_resume_for_job(swe_job)
        self.assertIsNotNone(swe_resume)
        self.assertIn("swe", swe_resume.name.lower())

        # FDE job
        fde_job = JobListing(
            id="job_fde_1",
            platform="greenhouse",
            title="Forward Deployed Engineer (FDE)",
            company="Palantir",
            location="Remote",
            url="https://boards.greenhouse.io/palantir/jobs/1"
        )
        fde_resume = self.profile_mgr.get_resume_for_job(fde_job)
        self.assertIsNotNone(fde_resume)
        self.assertIn("fde", fde_resume.name.lower())

        # Unmatched job -> default fallback
        unknown_job = JobListing(
            id="job_unk_1",
            platform="indeed",
            title="Senior Brand Marketing Manager",
            company="Target",
            location="Remote",
            url="https://indeed.com/viewjob?jk=1"
        )
        fallback_resume = self.profile_mgr.get_resume_for_job(unknown_job)
        self.assertIsNotNone(fallback_resume)

    def test_api_resumes_crud(self):
        # 1. List resumes
        r = self.client.get("/api/resumes")
        self.assertEqual(r.status_code, 200)
        data = r.json()
        self.assertIn("resumes", data)
        self.assertIsInstance(data["resumes"], list)

        # 2. Upload new resume
        dummy_content = b"%PDF-1.4 Mock CV Content"
        up_resp = self.client.post(
            "/api/resumes/upload",
            files={"file": ("test_devops.pdf", dummy_content)},
            data={"role": "DevOps Engineer", "is_default": "false"}
        )
        self.assertEqual(up_resp.status_code, 200)
        up_data = up_resp.json()
        self.assertTrue(up_data["success"])
        new_id = up_data["resume"]["id"]
        self.assertEqual(up_data["resume"]["role_pattern"], "DevOps Engineer")

        # 3. Test download resume
        dl_resp = self.client.get(f"/api/resumes/{new_id}/download")
        self.assertEqual(dl_resp.status_code, 200)
        self.assertEqual(dl_resp.content, dummy_content)

        # 4. Delete uploaded test resume and clean up test artifact
        del_resp = self.client.delete(f"/api/resumes/{new_id}")
        self.assertEqual(del_resp.status_code, 200)
        self.assertTrue(del_resp.json()["success"])
        test_file = Path("data/resumes/resume_devops_engineer.pdf")
        if test_file.exists():
            test_file.unlink()


if __name__ == "__main__":
    unittest.main()
