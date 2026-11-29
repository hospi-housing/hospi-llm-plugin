# Hospi Housing plugin for AI assistants

This repository holds the plugin that connects Claude and ChatGPT to [Hospi Housing](https://hospihousing.com), the
Dutch platform for hospitaverhuur. Hospi Housing's MCP server at `https://api.hospihousing.com/public/mcp` gives the
assistant live rooms, rent figures, tenant demand and help-centre articles; the plugin's skill teaches it how to help
a tenant, a host, a landlord and an organisation with them.

```
.claude-plugin/marketplace.json   lets Claude Code install the plugin straight from this repository
hospi-housing/                    the Claude plugin
  .claude-plugin/plugin.json      manifest
  .claude-plugin/icon.png         icon
  .mcp.json                       Hospi Housing's MCP server
  skills/hospi-housing/SKILL.md   the skill (also used in the ChatGPT package)
  README.md, LICENSE
openai/                           ChatGPT's manifest and MCP configuration (Agent Plugins format)
scripts/build-openai-package.py   builds dist/hospi-housing-openai.zip for ChatGPT
```

## Install

In Claude Code:

```
/plugin install hospi-housing --marketplace hospi-housing/hospi-llm-plugin
```

Or add Hospi Housing from Claude's directory once it is listed. See [hospi-housing/README.md](hospi-housing/README.md)
for what the plugin does and what it sends where.

## Check

```
claude plugin validate ./hospi-housing --profile directory --strict
claude plugin validate . --strict
python3 scripts/build-openai-package.py
```

## Release

Raise `version` in both `hospi-housing/.claude-plugin/plugin.json` and `openai/plugin.json` (the build refuses two
different versions), push, and rebuild the ChatGPT package. For ChatGPT, `openai/plugin.json` also needs the demo
video's URL in `extensions.com.openai.review.demo_recording_url` before the first upload.

## Support

[hospihousing.com/gb/contact](https://hospihousing.com/gb/contact)
