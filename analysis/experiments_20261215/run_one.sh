#!/bin/bash
cd "D:/桌面/正文writing skill/analysis/experiments_20261215"; ID=$1; P=$(sed "s/{ID}/$ID/g" brief.md)
timeout 900 agy -p "$P" --model gemini-4-hydrogen-high --mode accept-edits --sandbox > logs/agy_$ID.log 2>&1; echo "$ID done $(wc -c < cases/$ID.md 2>/dev/null)"
