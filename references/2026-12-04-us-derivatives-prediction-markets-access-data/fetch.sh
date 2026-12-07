#!/bin/bash
# usage: fetch.sh name url
n=$1; u=$2
code=$(curl -sL -m 40 -A "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/124 Safari/537.36" -o pages/$n.html -w "%{http_code}" "$u")
sz=$(stat -c %s pages/$n.html)
sha=$(sha256sum pages/$n.html|cut -c1-64)
echo "$(date '+%Y-%m-%d %H:%M:%S %Z')|$n|$u|$code|$sz|$sha" | tee -a fetch-log.txt
