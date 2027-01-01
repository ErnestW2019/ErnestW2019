#!/usr/bin/env bash
# Push this profile README repo to GitHub.
# Usage: ./push.sh [remote-url]
#   ./push.sh git@github.com:ErnestW2019/ErnestW2019.git
#   ./push.sh https://github.com/ErnestW2019/ErnestW2019.git
set -euo pipefail
cd "$(dirname "$0")"

REMOTE="${1:-git@github.com:ErnestW2019/ErnestW2019.git}"

if [ ! -d .git ]; then
  git init -b main
fi
git add -A
if ! git diff --cached --quiet; then
  git -c user.name="ErnestW2019" -c user.email="954712327@qq.com" \
    commit -m "feat(profile): add custom GitHub profile README & assets"
fi

if git remote get-url origin >/dev/null 2>&1; then
  git remote set-url origin "$REMOTE"
else
  git remote add origin "$REMOTE"
fi

echo "Pushing to $REMOTE ..."
git push -u origin main
echo "Done. Open https://github.com/ErnestW2019 to see your profile."
