# Market research

Gathered 21 December 2026 from public pages. Confidence tags: [H] primary or audited, [M] reported by the company or a news outlet, [L] a blog, often written by a competitor. Do not put an [L] figure in product copy.

## The two products the founders named

| | Gojiberry | Explee AutoGTM |
|---|---|---|
| What it does | Watches for buying signals, mostly on LinkedIn, scores leads against an ICP, runs LinkedIn outreach and some email, reports weekly | Paste a website URL, it finds leads from a claimed 105M company records, writes and sends cold email, handles replies |
| Price | $99 a month Pro, custom above [M] | About $0.03 per email, no subscription, free starting credit [L] |
| Traction | About $5M yearly recurring revenue, about 4,000 customers, team near 15, $4M seed on 9 December 2026 [M] | London company that made a video tool before. Launched mid 2026. No public numbers [L] |
| First customer | Founders at 20 person software companies about to hire a first sales rep [M] | Not stated |
| How it started | Sold the first $10K from a six-slide deck before writing code [M] | Not stated |
| Weak points reviewers name | Mostly LinkedIn, thin for audiences that are quiet there, light signals crowd out strong ones, per-seat cost [L] | Sponsored coverage only, so nothing independent |

## The rest of the field

| Group | Names | What we learn |
|---|---|---|
| Agents that replace the rep | 11x, Artisan | A former 11x employee put customer loss at 70 to 80 percent in 2025 [M]. Artisan's chief executive called first-generation products high churn, and LinkedIn briefly banned the company in January 2026 [M]. Buyers distrust full autonomy |
| Signal tools | Trigify, Valley, Unify, Salesmotion ($85 a month), Coldreach ($899 a month), Common Room ($2,500 a month, bought by Zoom in July 2026) [L] | Crowded. Signals alone are a feature |
| New CRMs | Lightfield ($47M), Dreamteam ($53M), Attio ($52M), Day AI ($20M), Aurasell ($30M seed) [M] | Well funded and aimed upmarket |
| Incumbents | HubSpot charges about $1 per qualified lead from its prospecting agent. Intercom prices its sales agent by outcome [M] | Pricing by result is arriving. About 4 percent of agent companies do it [L] |
| Plumbing | Unipile for LinkedIn and mail through one API, from about 49 euros a month for 10 accounts [L]. Its LinkedIn access works through LinkedIn's private interface, which carries account risk [L] | Useful in Release 5, behind an interface |

## Conditions we build under

- Cold email reply rates are near 3.4 percent on average by one 2026 benchmark, down from about 8.5 percent in 2019 [L]. Gmail and Microsoft reject bulk mail that fails SPF, DKIM and DMARC, and watch a 0.3 percent complaint line [M].
- LinkedIn's rules forbid automating a member's account [H].
- Per-meeting prices quoted in the market run from $50 to $300 [L].
- Prisma 7 has no MongoDB connector. Prisma recommends 6.19 for MongoDB [H].

## What this means for the product

1. The full run in one place, for small teams, with a person approving what leaves, is not what any of the above sells.
2. Sending is a commodity at three cents an email. Our value has to sit in timing, research quality and what happens after the reply.
3. Trust is the scarce thing. The evidence on every lead, the sources on every draft and the approval queue are the product, and they are also the answer to the churn the first agents had.
4. Nobody outside has confirmed any of this for Revora. See `.rstack/bets/os-release-1.md`.

## Sources

- [Dealroom on Gojiberry](https://dealroom.co/news/180357-gojiberry-raises-4m-seed-after-hitting-5m-arr-in-its-first-year/)
- [TechFundingNews on Gojiberry](https://techfundingnews.com/gojiberry-4m-seed-ai-sales-agent-us-expansion/)
- [ARR Club on Gojiberry](https://www.arr.club/signal/gojiberryai-hit-nearly-5m-arr-14-months-after-starting-from-zero)
- [SiliconANGLE on Gojiberry](https://siliconangle.com/2026/12/09/ai-sales-agent-startup-gojiberry-raises-4m-after-hitting-5m-in-recurring-revenue/)
- [Gojiberry help centre](https://help.gojiberry.ai/en/articles/12952486-what-is-gojiberry-how-does-it-work)
- [Gojiberry on G2](https://www.g2.com/products/gojiberryai/reviews)
- [TestingCatalog on Explee, sponsored](https://testingcatalog.com/explee-launches-autogtm-ai-agent-for-outbound-sales/)
- [Explee on G2](https://www.g2.com/products/explee/pricing)
- [TechCrunch on Artisan](https://techcrunch.com/2025/04/09/artisan-the-stop-hiring-humans-ai-agent-startup-raises-25m-and-is-still-hiring-humans)
- [SaaStr, six months of AI SDRs](https://www.saastr.com/6-months-of-ai-sdrs)
- [SiliconANGLE on Lightfield](https://siliconangle.com/2026/09/09/ai-native-crm-startup-lightfield-raises-47m-to-build-an-ai-agent-ready-replacement-for-salesforce/)
- [TechCrunch on Dreamteam](https://techcrunch.com/2026/11/16/freshworks-alums-raise-53m-to-take-on-salesforce-hubspot-with-ai-native-crm/)
- [Crunchbase News on GTM funding](https://news.crunchbase.com/sales-marketing/gtm-ai-startup-funding-netomi-hightouch/)
- [UserGems signal tools](https://www.usergems.com/blog/best-ai-sales-signal-tools-in-2026)
- [Salesmotion signal agents](https://salesmotion.io/blog/best-ai-sales-agents-signal-monitoring)
- [Rox on agent pricing](https://www.rox.com/articles/ai-sales-agent-pricing)
- [CX Today on HubSpot pricing](https://www.cxtoday.com/crm/hubspot-outcome-based-ai-pricing-breeze/)
- [Intercom on outcome pricing](https://www.intercom.com/blog/building-outcome-based-pricing-for-fin-for-sales/)
- [Unipile pricing](https://www.unipile.com/pricing/)
- [Linked API on Unipile](https://linkedapi.io/vs/unipile)
- [Validity 2026 benchmark](https://www.validity.com/wp-content/uploads/2026/03/2026-Benchmark-Report.pdf)
- [LinkedIn on automated activity](https://www.linkedin.com/help/linkedin/answer/90586)
- [Prisma on MongoDB in version 7](https://www.prisma.io/docs/orm/v7/core-concepts/supported-databases/mongodb)
- [tRPC Fastify adapter](https://trpc.io/docs/fastify)
