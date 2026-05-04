#!/usr/bin/env bash
set -euo pipefail
REPO_ROOT="$(cd "$(dirname "$0")" && pwd)"
SKILL_SRC="${REPO_ROOT}/skills/ai-compliance-qa"
DEST="${HOME}/.claude/skills/ai-compliance-qa"

if [[ -x "${REPO_ROOT}/.venv/bin/python" ]]; then
  PY="${REPO_ROOT}/.venv/bin/python"
else
  PY="python3"
fi

mkdir -p "${HOME}/.claude/skills"

if [[ "${DRY_RUN:-}" == "1" ]]; then
  echo "[dry-run] mkdir -p ${HOME}/.claude/skills"
  echo "[dry-run] ln -sfn ${SKILL_SRC} ${DEST}"
else
  ln -sfn "${SKILL_SRC}" "${DEST}"
fi

CFG="${SKILL_SRC}/config.yaml"
if ! grep -q '^\s*wechat_id:' "${CFG}"; then
  echo "WARN: ${CFG} is missing contact.wechat_id — escalation path will have no phone number."
fi

echo "Building index.json..."
"${PY}" "${REPO_ROOT}/skills/ai-compliance-qa/scripts/build_index.py"

echo "Verify with: claude --list-skills | grep ai-compliance-qa"
