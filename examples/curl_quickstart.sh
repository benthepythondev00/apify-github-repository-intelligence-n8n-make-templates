#!/usr/bin/env bash
set -euo pipefail

: "${APIFY_TOKEN:?Set APIFY_TOKEN from https://console.apify.com/settings/integrations}"

curl --silent --show-error --fail \
  --request POST \
  --url "https://api.apify.com/v2/acts/benthepythondev~github-repository-intelligence/run-sync-get-dataset-items?clean=true&format=json" \
  --header "Authorization: Bearer ${APIFY_TOKEN}" \
  --header "Content-Type: application/json" \
  --data '{"mode":"direct","repositoryUrls":"https://github.com/octocat/Spoon-Knife","includeReadme":true,"includeTopics":true,"includeLanguages":true}'
