import json
import pathlib
import subprocess
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parents[1]
SAMPLE_PATH = REPO_ROOT / "examples" / "live-sample-response.json"
EXPECTED_ENDPOINT = (
    "https://api.apify.com/v2/acts/benthepythondev~github-repository-intelligence/"
    "run-sync-get-dataset-items?clean=true&format=json"
)

N8N_FILES = (
    "workflows/n8n/github-repo-readme-rag-ingester.json",
    "workflows/n8n/github-trending-repos-tracker.json",
    "workflows/n8n/github-oss-license-stack-auditor.json",
)
MAKE_FILES = (
    "workflows/make/github-repo-readme-rag-ingester.blueprint.json",
    "workflows/make/github-trending-repos-tracker.blueprint.json",
    "workflows/make/github-oss-license-stack-auditor.blueprint.json",
)


class TestGitHubRepoIntelApifyTemplates(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.sample_rows = json.loads(SAMPLE_PATH.read_text(encoding="utf-8"))

    def test_sample_response_is_valid_live_data(self) -> None:
        self.assertEqual(len(self.sample_rows), 3)
        by_name = {r["full_name"]: r for r in self.sample_rows}
        self.assertIn("octocat/Spoon-Knife", by_name)
        self.assertEqual(by_name["octocat/Spoon-Knife"]["stars"], 14378)
        self.assertEqual(by_name["octocat/Spoon-Knife"]["readme"]["size"], 780)
        self.assertIn("EbookFoundation/free-programming-books", by_name)
        self.assertEqual(by_name["practical-tutorials/project-based-learning"]["license"], "MIT License")

    def test_n8n_workflows_structure_and_code_nodes(self) -> None:
        for rel in N8N_FILES:
            wf = json.loads((REPO_ROOT / rel).read_text(encoding="utf-8"))
            self.assertIn("name", wf)
            self.assertIn("nodes", wf)
            self.assertIn("connections", wf)
            http_nodes = [n for n in wf["nodes"] if n["type"] == "n8n-nodes-base.httpRequest"]
            self.assertEqual(len(http_nodes), 1, rel)
            params = http_nodes[0]["parameters"]
            self.assertEqual(params["url"], EXPECTED_ENDPOINT)
            self.assertEqual(params["method"], "POST")
            headers = {h["name"].lower(): h["value"] for h in params["headerParameters"]["parameters"]}
            self.assertIn("APIFY_TOKEN", headers["authorization"])

            code_nodes = [n for n in wf["nodes"] if n["type"] == "n8n-nodes-base.code"]
            self.assertEqual(len(code_nodes), 1, rel)
            js_code = code_nodes[0]["parameters"]["jsCode"]
            harness = (
                "const sample = " + json.dumps(self.sample_rows) + ";\n"
                "const $input = { all: () => [{ json: sample }] };\n"
                "const fn = new Function('$input', " + json.dumps(js_code) + ");\n"
                "const out = fn($input);\n"
                "console.log(JSON.stringify(out));\n"
            )
            proc = subprocess.run(["node", "-e", harness], text=True, capture_output=True, check=True)
            rows = json.loads(proc.stdout)
            self.assertIsInstance(rows, list, rel)
            self.assertEqual(len(rows), 3, rel)
            self.assertIn("json", rows[0], rel)
            if rel.endswith("github-repo-readme-rag-ingester.json"):
                self.assertEqual(rows[0]["json"]["full_name"], "octocat/Spoon-Knife")
                self.assertEqual(rows[0]["json"]["readme_chars"], 780)
                self.assertIn("HTML", rows[0]["json"]["languages_csv"])
            elif rel.endswith("github-trending-repos-tracker.json"):
                self.assertEqual(rows[0]["json"]["rank"], 1)
                self.assertEqual(rows[0]["json"]["full_name"], "EbookFoundation/free-programming-books")
                self.assertTrue(rows[0]["json"]["has_readme"])
            elif rel.endswith("github-oss-license-stack-auditor.json"):
                by_name = {item["json"]["full_name"]: item["json"] for item in rows}
                self.assertFalse(by_name["octocat/Spoon-Knife"]["has_license"])
                self.assertTrue(by_name["practical-tutorials/project-based-learning"]["is_permissive_license"])
                self.assertGreater(by_name["octocat/Spoon-Knife"]["primary_language_share_pct"], 50)

    def test_make_blueprints_structure(self) -> None:
        for rel in MAKE_FILES:
            bp = json.loads((REPO_ROOT / rel).read_text(encoding="utf-8"))
            self.assertIn("name", bp)
            self.assertIn("flow", bp)
            self.assertGreaterEqual(len(bp["flow"]), 3)
            http_mod = bp["flow"][0]
            self.assertEqual(http_mod["module"], "http:ActionSendData")
            self.assertEqual(http_mod["mapper"]["url"], EXPECTED_ENDPOINT)
            headers = {h["name"].lower(): h["value"] for h in http_mod["mapper"]["headers"]}
            self.assertIn("YOUR_APIFY_TOKEN", headers["authorization"])
            json.loads(http_mod["mapper"]["data"])

    def test_schema_jsonld_and_hygiene(self) -> None:
        schema = json.loads((REPO_ROOT / "schema.jsonld").read_text(encoding="utf-8"))
        self.assertEqual(schema["@context"], "https://schema.org")
        self.assertEqual(schema["@graph"][0]["@type"], "SoftwareSourceCode")
        llms = (REPO_ROOT / "llms.txt").read_text(encoding="utf-8")
        self.assertIn("https://apify.com/benthepythondev/github-repository-intelligence", llms)

        for path in REPO_ROOT.rglob("*"):
            if not path.is_file() or "__pycache__" in path.parts or ".git" in path.parts:
                continue
            rel = path.relative_to(REPO_ROOT).as_posix()
            if rel.startswith(("examples/", "tests/")):
                continue
            text = path.read_text(encoding="utf-8", errors="ignore")
            self.assertNotIn("\u2014", text, f"em dash found in {rel}")
            self.assertNotIn("\u2013", text, f"en dash found in {rel}")


if __name__ == "__main__":
    unittest.main()
