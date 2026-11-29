# Hospi Housing for Claude

Find a room with a host in the Netherlands, or rent one out, without leaving the conversation. This plugin connects
Claude to [Hospi Housing](https://hospihousing.com), the Dutch platform for hospitaverhuur (renting a room in the home
of a host who lives there), and teaches Claude how to use it well.

## What it does

- **For people looking for a room:** searches the rooms online on Hospi Housing by city, all-in budget, dates, type,
  number of people and size; shows a room's full details; lists the cities with rooms.
- **For hosts, landlords and organisations:** estimates what a room, studio or home lets for in a city, shows how
  much tenant demand there is (low, medium or high) and explains how to start renting out through Hospi Housing.
- **For everyone:** finds Hospi Housing help-centre articles on contracts, the rules for hospitaverhuur and room
  rental per municipality, taxes and allowances such as huurtoeslag.

Every answer links to hospihousing.com. Contacting a host, viewings, contracts and putting a room online happen there,
with a free account: the plugin only reads.

## How to use it

Add it from Claude's directory, or in Claude Code install it from this repository:

```
/plugin install hospi-housing --marketplace hospi-housing/hospi-llm-plugin
```

Then ask in your own words, in English or Dutch. For example:

- "Find me a room in Utrecht under €700 a month from February."
- "I have a spare room in my house in Leiden. What could I ask for it, and are there tenants?"
- "Kan ik huurtoeslag krijgen als ik bij een hospita woon?"

## What it contains

- `skills/hospi-housing/SKILL.md`: instructions that tell Claude when to use Hospi Housing and how to help tenants,
  hosts, landlords and organisations with it.
- `.mcp.json`: the address of Hospi Housing's connector, a remote MCP server.

The plugin runs no code of its own.

## What it sends, and where

The plugin's only outside connection is Hospi Housing's MCP server at `https://api.hospihousing.com/public/mcp`,
run by Hospi Housing. When Claude uses one of its tools, it sends that server the tool's arguments: a city, a budget,
dates, a room id or link, a help question, an audience and a language. It sends no name, account, email address or
other personal details, and the server needs no sign-in.

The server answers with public listing data and figures computed from it. It logs each call's tool, city and number of
results, without the name or account of the person asking; like any website, its hosting keeps standard access logs.
See Hospi Housing's [privacy policy](https://hospihousing.com/gb/privacy).

## Support

Questions or problems: [hospihousing.com/gb/contact](https://hospihousing.com/gb/contact).
