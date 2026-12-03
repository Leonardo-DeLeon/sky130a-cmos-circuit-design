#!/usr/bin/env bash
set -euo pipefail
find . -type f ! -path './.mplcache/*' ! -name SHA256SUMS.txt -print0 |
    sort -z | xargs -0 sha256sum > SHA256SUMS.txt
sha256sum --quiet -c SHA256SUMS.txt
