# GitHub Repository Intelligence n8n & Make Workflow Templates for Apify (MIT)

This repository provides three ready-to-import n8n workflows and three matching Make.com scenario blueprints for [GitHub Repository Intelligence - GitHub Repository Scraper](https://apify.com/benthepythondev/github-repository-intelligence) on Apify. Each template calls `POST https://api.apify.com/v2/acts/benthepythondev~github-repository-intelligence/run-sync-get-dataset-items?clean=true&format=json` with your `APIFY_TOKEN` Bearer header and returns structured public GitHub repository metadata (28 to 29 fields per row) plus full decoded README content without managing GitHub pagination, base64 README decoding, or headless browsers.

- **Apify Actor:** [benthepythondev/github-repository-intelligence](https://apify.com/benthepythondev/github-repository-intelligence) (Actor ID `VoHq0w6n9VgnANxZF`, build `1.0.57`, 1,955 total runs, 93 total users)
- **Endpoint:** `POST https://api.apify.com/v2/acts/benthepythondev~github-repository-intelligence/run-sync-get-dataset-items?clean=true&format=json`
- **Companion MCP server:** [benthepythondev00/apify-github-repository-intelligence-mcp](https://github.com/benthepythondev00/apify-github-repository-intelligence-mcp)
- **License:** MIT (`LICENSE`)
- **Author:** [benthepythondev00](https://github.com/benthepythondev00)
- **Last verified:** 2026-12-25 (live Apify build `1.0.57` runs `t59xZqxylLhoRjWtD` and `GcUeNz1Ik7TNkQVXw`, datasets `JQWmPzdCxA2yMKXUY` and `BiU8WXjLDDQ2dYZh6`)

## Included templates

| Template | n8n file | Make.com blueprint | What it automates |
|---|---|---|---|
| README RAG Ingester | `workflows/n8n/github-repo-readme-rag-ingester.json` | `workflows/make/github-repo-readme-rag-ingester.blueprint.json` | Daily direct-mode pull of repository metadata and decoded `readme.content` flattened for Pinecone, Qdrant, Supabase, or Notion RAG pipelines |
| Trending Repos Tracker | `workflows/n8n/github-trending-repos-tracker.json` | `workflows/make/github-trending-repos-tracker.blueprint.json` | Scheduled GitHub search monitor sorted by stars descending with `fork_to_star_ratio` and topic lists for Google Sheets, Airtable, or Slack digests |
| OSS License & Stack Auditor | `workflows/n8n/github-oss-license-stack-auditor.json` | `workflows/make/github-oss-license-stack-auditor.blueprint.json` | Multi-repo dependency due-diligence audit computing primary language byte share, `has_license`, `is_archived`, and open issue counts |

## How to import into n8n (3 steps)

1. Get your Apify API token from [Apify Console Integrations](https://console.apify.com/settings/integrations) and inspect the Actor on [Apify Store](https://apify.com/benthepythondev/github-repository-intelligence).
2. In n8n, set the `APIFY_TOKEN` environment variable (or replace `={{ 'Bearer ' + $env.APIFY_TOKEN }}` in the HTTP Request node header with your Apify Bearer credential).
3. Open a new workflow in n8n, choose **Import from File**, and upload any JSON file from `workflows/n8n/`.

## How to import into Make.com (3 steps)

1. Open your Make.com dashboard and create a new Scenario.
2. Click the bottom toolbar menu (**...**), choose **Import Blueprint**, and upload any `.blueprint.json` file from `workflows/make/`.
3. Open module 1 (`HTTP - Make a request`) and replace `{{YOUR_APIFY_TOKEN}}` in the `Authorization` header with your token from [Apify Console Integrations](https://console.apify.com/settings/integrations).

## Copy-paste code quickstarts

### cURL (`examples/curl_quickstart.sh`)

```bash
curl --request POST \
  --url "https://api.apify.com/v2/acts/benthepythondev~github-repository-intelligence/run-sync-get-dataset-items?clean=true&format=json" \
  --header "Authorization: Bearer YOUR_APIFY_TOKEN" \
  --header "Content-Type: application/json" \
  --data '{"mode":"direct","repositoryUrls":"https://github.com/octocat/Spoon-Knife","includeReadme":true,"includeTopics":true,"includeLanguages":true}'
```

### Node.js (`examples/fetch_repositories.mjs`) and Python (`examples/fetch_repositories.py`)

```bash
APIFY_TOKEN=YOUR_APIFY_TOKEN node examples/fetch_repositories.mjs "language:python stars:>1000" 5
APIFY_TOKEN=YOUR_APIFY_TOKEN python3 examples/fetch_repositories.py "language:python stars:>1000" 5
```

## Live sample response (verified 2026-12-25)

Three verbatim live rows from Apify build `1.0.57` runs `t59xZqxylLhoRjWtD` (dataset `JQWmPzdCxA2yMKXUY`) and `GcUeNz1Ik7TNkQVXw` (dataset `BiU8WXjLDDQ2dYZh6`) are committed in `examples/live-sample-response.json`. Excerpt from `octocat/Spoon-Knife`:

```json
{
  "name": "Spoon-Knife",
  "full_name": "octocat/Spoon-Knife",
  "owner": {
    "login": "octocat",
    "type": "User",
    "url": "https://github.com/octocat"
  },
  "description": "This repo is for demonstration purposes only.",
  "url": "https://github.com/octocat/Spoon-Knife",
  "language": "HTML",
  "stars": 14378,
  "forks": 162596,
  "watchers": 14378,
  "open_issues": 22110,
  "topics": [],
  "license": null,
  "languages": {
    "HTML": 355,
    "CSS": 256
  },
  "readme": {
    "name": "README.md",
    "path": "README.md",
    "size": 780,
    "html_url": "https://github.com/octocat/Spoon-Knife/blob/main/README.md",
    "download_url": "https://raw.githubusercontent.com/octocat/Spoon-Knife/main/README.md"
  },
  "index": 1,
  "source_url": "https://github.com/octocat/Spoon-Knife"
}
```

## Apify pay-per-event pricing

Verified from [GitHub Repository Intelligence on Apify](https://apify.com/benthepythondev/github-repository-intelligence) on 2026-12-25:

| Apify Plan | Per Repository Result (`apify-default-dataset-item`) | Per 1,000 Repositories | Run Start (`apify-actor-start`, per GB) |
|---|---|---|---|
| Free | $0.02 | $20.00 | $0.00005 |
| Bronze | $0.018 | $18.00 | $0.000045 |
| Silver | $0.017 | $17.00 | $0.0000425 |
| Gold | $0.016 | $16.00 | $0.00004 |

## Run offline validation tests

```bash
python3 -m unittest discover -s tests -p "test_*.py" -v
```

The test suite validates every n8n workflow JSON, executes every n8n Code node in Node.js against `examples/live-sample-response.json`, validates every Make.com blueprint structure, and checks `schema.jsonld` and `llms.txt`.

## Frequently asked questions

### Do these templates require a GitHub token?
No. Only `APIFY_TOKEN` is required. For high-volume searches or large URL batches, add an optional `"githubToken": "ghp_..."` field in the JSON request body to raise GitHub's rate limit from 60 to 5,000 requests per hour.

### Can I map the output into Google Sheets, Airtable, Notion, or a vector database?
Yes. Every n8n Code node and Make.com `SetVariables` module outputs flat fields (`full_name`, `url`, `stars`, `forks`, `open_issues`, `language`, `license`, `topics_csv`, `readme_chars`, `readme_excerpt`, `pushed_at`) ready to connect to downstream storage or RAG indexing steps.

### Is there an MCP server for Claude, Cursor, or ChatGPT?
Yes. See the companion MIT-licensed MCP wrapper kit: [benthepythondev00/apify-github-repository-intelligence-mcp](https://github.com/benthepythondev00/apify-github-repository-intelligence-mcp).
