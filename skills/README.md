# Agent skills

SKILL.md packages for AI coding agents and assistants that support Agent Skills (Claude Code, Claude apps, Codex and others). Each skill tells the agent when to use a Minvaro tool, how to call it through the Apify API with the user's own `APIFY_TOKEN`, and which output fields matter. Each includes a standard-library Python script, `scripts/run_actor.py`.

| Skill | Tool |
|---|---|
| [website-contact-enrichment](website-contact-enrichment/SKILL.md) | https://apify.com/minvaro/website-contact-enrichment |
| [shopify-price-monitor](shopify-price-monitor/SKILL.md) | https://apify.com/minvaro/shopify-price-monitor |
| [ats-jobs-radar](ats-jobs-radar/SKILL.md) | https://apify.com/minvaro/ats-jobs-radar |

Install for Claude Code: copy a skill folder into `~/.claude/skills/` (personal) or `.claude/skills/` (project).

Prefer MCP? The same tools are available through the hosted Apify MCP server; see https://minvaro-hq.github.io/mcp/
