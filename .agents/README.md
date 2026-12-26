# Agent skills

`skills/` holds unmodified copies of the skills in
[dlworrell/agent-skills](https://github.com/dlworrell/agent-skills), so that
any AI agent working in this repository can use them. Codex, GitHub Copilot
and Capy read this folder. Claude Code gets the same skills from a plugin.

- **Source commit:** `ab3aaf644f5ceb924b29b03c4c23e98a953721e6`
- **Licence:** MIT ([skills/LICENSE](skills/LICENSE)), except `iterate-pr`,
  which is Apache-2.0 ([its licence](skills/iterate-pr/LICENSE)).
- **Permission:** Catylist ADR-0023, Agent Skills in Governed Repositories.

## Authority

Skills are working advice, not policy. The Catylist Code of Conduct, Catylist
ADRs, AES standards and this repository's own ADRs and documentation win
wherever a skill differs. A skill never permits an agent to merge, approve,
rewrite history, delete or publish.

## Upstream wording

The copies keep their upstream text, which was written for the plugin they come
from. In this repository:

- "This repo" means `dlworrell/agent-skills`. The plugin manifest, the personas
  in `agents/` (such as `../../agents/accessibility-auditor.md`) and the slash
  commands (such as `/ship`, `/build`, `/review` and `/test`) are not here. Read
  the personas and commands
  [at the source commit](https://github.com/dlworrell/agent-skills/tree/ab3aaf644f5ceb924b29b03c4c23e98a953721e6),
  or do that step yourself.
- `frontend-ui-engineering` names WCAG 2.1 AA in a heading, and its checklist
  names 2.2 AA. Use 2.2 AA, which also covers 2.1 AA.

## Updating

Do not edit the copies here. Change the skill in dlworrell/agent-skills, then
replace the whole `skills/` folder from one commit and update the source
commit above. To check for drift:

```sh
git clone https://github.com/dlworrell/agent-skills /tmp/agent-skills
git -C /tmp/agent-skills checkout ab3aaf644f5ceb924b29b03c4c23e98a953721e6
diff -r /tmp/agent-skills/skills .agents/skills
```

The only expected difference is `LICENSE`, copied from that repository's root.
