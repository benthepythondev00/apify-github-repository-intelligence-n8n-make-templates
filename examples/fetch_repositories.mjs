#!/usr/bin/env node
/**
 * Quickstart script to query GitHub Repository Intelligence on Apify.
 * Usage: APIFY_TOKEN=... node examples/fetch_repositories.mjs "language:python stars:>1000" 5
 */

const ENDPOINT =
  "https://api.apify.com/v2/acts/benthepythondev~github-repository-intelligence/run-sync-get-dataset-items?clean=true&format=json";

async function main() {
  const token = (process.env.APIFY_TOKEN || "").trim();
  if (!token) {
    console.error("Set APIFY_TOKEN from https://console.apify.com/settings/integrations");
    process.exit(1);
  }
  const searchQuery = process.argv[2] || "language:python stars:>1000";
  const maxResults = Number(process.argv[3] || 5);
  const payload = {
    mode: "search",
    searchQuery,
    sortBy: "stars",
    maxResults,
    includeReadme: true,
    includeTopics: true,
    includeLanguages: true,
  };
  if (process.env.GITHUB_TOKEN) {
    payload.githubToken = process.env.GITHUB_TOKEN.trim();
  }

  const res = await fetch(ENDPOINT, {
    method: "POST",
    headers: {
      Authorization: `Bearer ${token}`,
      "Content-Type": "application/json",
      Accept: "application/json",
    },
    body: JSON.stringify(payload),
  });
  const text = await res.text();
  if (!res.ok) {
    console.error(`Apify error HTTP ${res.status}: ${text.slice(0, 300)}`);
    process.exit(1);
  }
  const rows = JSON.parse(text);
  for (const row of rows) {
    if (!row.full_name) continue;
    const readmeChars = row.readme?.content ? row.readme.content.length : 0;
    console.log(`${row.full_name} | stars=${row.stars} | lang=${row.language} | license=${row.license} | readme_chars=${readmeChars}`);
  }
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
