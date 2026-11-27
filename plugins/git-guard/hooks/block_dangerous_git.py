"""PreToolUse hook: blocks git commands that destroy work or rewrite history.

Based on git-guardrails-claude-code from mattpocock/skills (MIT). Changes: a normal `git push` IS allowed
(the original blocks every push); only destructive commands are blocked. Text inside quotes (commit messages,
strings) is ignored. Works for both the Bash and PowerShell tools. No dependencies beyond Python 3.

Exit code 2 = blocked (the reason goes to stderr, which Claude reads).
"""
import json
import re
import sys

DANGEROUS = [
    (r"\bgit\b.*\bpush\b.*(\s--force\b|\s--force-with-lease\b|\s-f\b|\s\+\S)", "force push"),
    (r"\bgit\b.*\bpush\b.*(\s--delete\b|\s-d\b|\s:\S)", "deleting a remote branch or tag"),
    (r"\bgit\b.*\breset\b.*--hard\b", "reset --hard"),
    (r"\bgit\b.*\bclean\b.*\s-[a-zA-Z]*f", "clean -f"),
    (r"\bgit\b.*\bbranch\b.*\s-D\b", "branch -D"),
    (r"\bgit\b.*\b(checkout|restore)\b(\s+--)?\s+\.(\s|$|;|&|\|)", "discarding all changes"),
    (r"\bgit\b.*\bstash\b\s+(drop|clear)\b", "deleting stashes"),
    (r"\bgit\b.*\btag\b.*\s(-d|--delete)\b", "deleting a tag"),
    (r"\bgit\b.*\bfilter-(branch|repo)\b", "rewriting history"),
]

try:
    data = json.load(sys.stdin)
except Exception:
    sys.exit(0)
command = (data.get("tool_input") or {}).get("command") or ""
# Quoted text (commit messages, strings) is not a command.
unquoted = re.sub(r"'[^']*'|\"[^\"]*\"", "''", command)

for pattern, name in DANGEROUS:
    if re.search(pattern, unquoted):
        print(
            f"BLOCKED ({name}): '{command}'. The user does not allow this git command. "
            "If it is really needed, explain why and ask the user to run it themselves.",
            file=sys.stderr,
        )
        sys.exit(2)
sys.exit(0)
