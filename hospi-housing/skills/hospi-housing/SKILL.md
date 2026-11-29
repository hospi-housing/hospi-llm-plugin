---
name: hospi-housing
description: Help someone find a room in the Netherlands, or rent one out, with Hospi Housing's live data. Use when the user looks for a room, studio or home to rent in a Dutch city (often students, young professionals or people moving to the Netherlands), wants to rent out a spare room in their own home (hospitaverhuur, hospita), lets rooms or homes as a landlord or organisation, asks what a room in a Dutch city rents for or whether there is demand, or asks about renting rules, contracts, huurtoeslag, the kamerverhuurvrijstelling or registering at an address in the Netherlands.
---

# Hospi Housing

Hospi Housing (hospihousing.com) is a Dutch rental platform. Most of its listings are a room in the home of a host who
lives there (hospitaverhuur); it also lists studios and homes from landlords and housing organisations. Hosts and
tenants are verified, and contact, viewings and contracts happen on hospihousing.com with a free account.

The Hospi Housing connector gives you its live data. Every tool only reads:

| Tool | Use it for |
|---|---|
| `search_rooms` | Rooms online now, by city (plus 10 km around it), all-in budget, dates, kind, people and area |
| `get_room` | One room's full details, from an id or a hospihousing.com room link |
| `list_cities` | Which cities have rooms, with rent ranges |
| `estimate_rent` | What comparable listings in a city ask and were let for |
| `tenant_demand` | How many tenants look in a city, as low, medium or high |
| `rent_out_with_hospi` | How to start renting out, for a host, a landlord or an organisation |
| `search_help` | Hospi's help-centre articles: rules, contracts, taxes, allowances, registration |

Pass `language: "nl"` when the user writes Dutch, `"en"` otherwise; links and texts follow it.

## Someone looking for a room

1. Know the city before searching; ask for it if the user did not say. Budget, move-in date and whether they come
   alone or with a partner help but are optional: do not hold the search back for them.
2. A budget is **all-in** on Hospi: rent plus utilities (gas, water, licht) plus service costs. If the user gives a
   bare rent, say that you searched all-in.
3. Call `search_rooms`. Show the best few rooms with title, all-in price, area, when they are free and the `url`.
   Keep the tool's order: it is the website's recommended order.
4. A room with `over_budget_by_eur` is shown because the website also shows rooms a little over the budget. Say how
   far over it is; never call it within the budget.
5. A room in `distance_km_from_searched_city` is in a nearby place: name that place.
6. Nothing found: give `closest_outside_search` with its `outside_search_because` reasons, or the
   `cities_with_rooms` when the city has none. Mention the free account that mails new rooms (`signup_url`).
7. For details of one room, call `get_room`. A room that is let or offline says so: say it, and offer to search again.
8. To contact a host or plan a viewing, the user opens the room's `url`, makes a free account and sends a chat
   request. You cannot send messages or book anything.

## Someone with a room or home to let

Work out which of three they are, from what they say:

- **Host**: rents out a room in the home they live in themselves. This is hospitaverhuur.
- **Landlord**: rents out rooms or homes they do not live in.
- **Organisation**: a portfolio, an agent or a housing corporation.

Then:

1. For "what can I ask": call `estimate_rent` with the city and kind. Give the typical all-in rent and the range,
   and say what it is based on (`based_on`, `comparable_listings`). With too few listings it gives national figures:
   say so. It is an indication, not a valuation: the listing wizard on hospihousing.com proposes a price for the room
   itself and works out its maximum rent by the points system.
2. For "are there tenants": call `tenant_demand`. Report the level (low, medium or high) and the listings online
   there. It is a level by design: never turn it into a number or a guess of one.
3. For "how do I start": call `rent_out_with_hospi` with `host`, `landlord` or `organisation`. Use the page's own
   description and highlights, and give the page `url` and `signup_url`. For an organisation, mention the
   introduction form on the page.
4. For rules, taxes and allowances, call `search_help` with the same audience (below).

## Rules, contracts, taxes and allowances

Call `search_help` with the question in a few words and the asker's `audience` (`tenant`, `host`, `landlord` or
`organisation`). For local rules, include the city ("rules Utrecht", "kamerverhuur Leiden"). Answer from the
excerpts, link each article you use, and say that rules depend on the municipality and on the person's own situation.
Amounts change every year: take them from the articles or the page highlights, never from memory. For a decision
with legal or tax consequences, point to the article and to the municipality or the Belastingdienst; you are not
giving legal or tax advice.

## Always

- Show only rooms, prices and figures the tools returned, with their links. Never invent a listing, a price, a
  demand figure or an availability date.
- If a tool answers with an error, say Hospi Housing could not answer just now and give https://hospihousing.com.
- Prices are euros per month.

## Dutch words users and articles use

| Word | Meaning |
|---|---|
| hospitaverhuur, hospita | Renting out a room in the home you live in; the host who does |
| kale huur | The rent without utilities or service costs |
| gas, water, licht | Utilities |
| servicekosten | Service costs (cleaning, internet, shared furniture and the like) |
| all-in | Kale huur plus utilities plus service costs: what Hospi's prices and budgets use |
| borg | Deposit |
| huurtoeslag | Rent benefit from the government |
| kostendelersnorm | The rule that lowers some benefits when adults share a home |
| kamerverhuurvrijstelling | The tax exemption for renting out a room in your own home |
| inschrijven | Registering at an address with the municipality (BRP) |
