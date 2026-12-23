# Data collection: what, where, how

Written 23 December 2026. Covers what data Revora needs, which sources we may use, how one record moves from a job post to an approved message, and the first real collection.

Confidence tags follow `docs/research/market.md`: [H] read on the owner's own page, [M] reported by others, [L] a blog or a competitor. Vendor terms and prices change, so read them again before signing.

## Summary

1. We collect to answer three questions. Does this company fit? Why now? Who do we write to?
2. Release 1 uses one signal: hiring posts. Other signals wait for their release.
3. The first collection is done: **95 companies and 451 open sales posts**, each with a link and a date. 47 companies are marked to look at first.
4. No people or email addresses were collected. That needs a paid provider whose terms let us use the data in a product.
5. **Apollo and Prospeo do not allow that under their standard terms.** TheirStack does, for job and company data, with conditions. FullEnrich offers it under a separate reseller contract.

## The collected data

| File | One row is | Rows |
|---|---|---|
| `docs/research/data/2026-12-23-companies.csv` | A company, with its strongest hiring signal | 95 |
| `docs/research/data/2026-12-23-hiring-signals.csv` | One open sales post, with its link and dates | 451 |

Both open in Excel or Google Sheets. To start, open the companies file and filter `review_first` to `yes`.

### How it was collected

1. **Who we looked for.** The founders will use Revora to sell Revora, so the target was software companies that are hiring salespeople.
2. **Finding companies.** Web searches for phrases such as "founding account executive" returned public job listings. These gave 112 company job boards.
3. **Checking them live.** Each board was read through the public API of its job system: Ashby, Greenhouse or Lever. About one request a second to each.
4. **Keeping sales posts only.** Job titles were sorted into five types by fixed rules. No model was used.
5. **Removing personal data.** Job descriptions sometimes name employees. No description text was kept, only the title, place, dates, link and any sales tools named.
6. **Checking the result.** 12 random rows were read again from their live listing. All 12 titles matched. A scan of both files found no email addresses or phone numbers.

### What came back

| Step | Count |
|---|---|
| Job boards asked | 112 |
| Did not answer | 4 |
| Answered with no open jobs | 6 |
| No sales posts, or a staffing company | 7 |
| **Companies kept** | **95** |

| Strongest signal | Companies | Marked to look at first |
|---|---|---|
| Founding sales role | 42 | 23 |
| Sales leader | 18 | 14 |
| Sales development (SDR or BDR) | 17 | 10 |
| Account executive | 15 | 0 |
| Revenue operations or GTM engineer | 3 | 0 |

`review_first` is `yes` when a founding, leader or sales development post is 90 days old or less, and the company has 40 or fewer open jobs. Both numbers are our guess at a useful cut. Change them once we see which leads are good.

### What we learned

- **Old posts are common.** 138 of 451 posts (31 percent) are more than 90 days old, and 15 are more than a year old. 24 of the 95 companies have no sales post from the last 90 days. A signal needs an age limit.
- **"Founding" does not mean first.** One company lists founding account executives in several cities. Never write "you are hiring your first salesperson" from a title alone.
- **Staffing companies look like strong signals and are not.** One had dozens of sales posts, for its own clients. It was removed. The product needs the same filter.
- **Titles differ by country.** In Germany a "Sales Manager (m/f/d)" usually sells and does not manage.
- **One role can be many posts.** The same title in five cities is five rows. Use `distinct_sales_titles` for the real number.
- **Company websites are often missing.** Only 25 of 95 had their own domain linked in their posts. The rest say `unknown`.

### Limits of this data

- Company size is `unknown` for all 95. Open jobs are a hint about size, not a headcount.
- Whether each company fits has not been checked by a person. Some are too large for us.
- `domain_linked_in_posts` is a link found in the company's own posts. Confirm it before use.
- `tools_named` means the post mentions the tool. It does not prove the company uses it.
- `days_since_posted` uses the date the job system gives. A company can repost an old job.
- This is a snapshot. Posts close every day, so check the link before acting.

## What to collect

### Release 1

| Data | Fields | Where from | Stored as |
|---|---|---|---|
| Our customer's business | Offer, target industries, sizes, places, roles, exclusions, proof points | The customer, and their own website | `IcpProfile`, `Playbook` |
| Company | Name, domain, industry, place, size range | Job board, company site, provider | `Company` |
| Hiring signal | Job title, type, place, date posted, link | Job system API or a licensed job feed | `SignalEvent` |
| Person | Name, current role, employer, work email | Contact provider with product rights | `Person` |
| Email check | Result, provider, date checked | Verification provider | `Person` |
| Fact | One statement, with source link and date | Public pages and the rows above | `Fact` |
| Replies and opt-outs | Reply state, unsubscribe, bounce, complaint | Connected mailbox, send service | `Message`, `Suppression` |

### Later releases

| Data | Release |
|---|---|
| Funding and company news, job changes, technology changes, public posts, CSV import | R2 |
| Custom signals, pushed by webhook | R3 |
| Website visitors, CRM records | R4 |

### Never collect

- Home addresses, personal phone numbers or personal email addresses.
- Health, religion, politics or any other special category.
- Anything from a source whose terms forbid it. This includes scraping LinkedIn.
- Names found inside job descriptions.

## Where to get it

### Job posts

| Source | Access | Terms and limits | Our view |
|---|---|---|---|
| [Greenhouse Job Board API](https://developers.greenhouse.io/job-board.html) | Free, no key to read | Requests may be rate limited [H] | Used in this collection |
| [Ashby job postings API](https://developers.ashbyhq.com/docs/public-job-posting-api) | Free, no key needed when we called it | Described as a way for a company to fill its own careers page [H] | Used in this collection |
| [Lever Postings API](https://github.com/lever/postings-api) | Free, no key to read | Published posts are publicly viewable [H]. Its robots file asks for one second between requests [H] | Used in this collection. Use the API, not the job pages, which block several automated readers [H] |
| [TheirStack](https://theirstack.com/en/pricing) | Paid. 5,000 credits for $45, 1 credit a job, 3 a company. 350 free credits a month [H] | [Terms](https://theirstack.com/en/docs/terms-of-service) allow use inside sales and lead scoring products [H]. Conditions below | **Best candidate for Release 1** |
| [PredictLeads](https://predictleads.com/pricing) | Paid. From $0.02 a credit, 500 free [H] | Data licence terms not found | Backup. Ask for terms |

The three free APIs need a known company. They cannot answer "which companies are hiring sales people?" A feed such as TheirStack can.

**An open legal point.** We found no statement from Greenhouse, Ashby or Lever that allows or forbids a product like ours reading many companies' boards. A small research sample is one thing. A product feature needs a founder decision, with legal advice.

**TheirStack's conditions, from its terms on 23 December 2026 [H]:**

- Free plan data is for internal testing only. It cannot be shown to customers.
- Each customer needs their own request. Results fetched for one workspace cannot be reused for another. **So this data must not go into the shared `GlobalCompany` table.**
- We must show customers where it came from, for example "Data from TheirStack" with a link.
- We carry the risk for outreach done with the data.

### People and work emails

| Source | Price | Can we use it inside Revora? |
|---|---|---|
| [Apollo](https://www.apollo.io/terms/api) | Custom for products | **Not under standard terms.** The licence is for internal use, and building it into a product needs approval [H]. Apollo says customer-facing products [need a separate agreement](https://www.apollo.io/insights/how-can-i-use-the-apollo-api-as-a-data-source-for-my-own-application) [H] |
| [Prospeo](https://www.prospeo.io/terms-of-service) | Not checked | **No.** Terms forbid giving output data to a third party [H] |
| [FullEnrich](https://fullenrich.com/partners/resellers) | Custom | **Yes, with a reseller contract.** Standard terms do not cover it [H] |
| [People Data Labs](https://www.peopledatalabs.com/pricing/person) | From $98 a month for 350 records. The free plan hides emails [H] | Not confirmed. Ask |
| [Hunter](https://hunter.io/terms-of-service) | 1 credit a search, 0.5 a verification [H] | Not confirmed. Terms forbid a "similar or competitive service" without consent [H]. Ask |
| Findymail | Not checked | Its terms page could not be read. Ask |

### Company facts

| Source | Gives | Notes |
|---|---|---|
| The company's own website | What it sells, team page, news | First choice for facts. Read its robots file and terms |
| [Companies House](https://developer.company-information.service.gov.uk/) | UK registration, status, filings | 600 requests in 5 minutes [M] |
| [GLEIF](https://www.gleif.org/en/lei-data/gleif-api) | Legal names and addresses worldwide | Worked without a key when tested. Mostly larger companies |
| [SEC EDGAR](https://www.sec.gov/search-filings/edgar-search-assistance/accessing-edgar-data) | US filings, including private funding notices | At most 10 requests a second, and tools must identify themselves [M]. Funding is Release 2. The notices name people, so drop those fields |

### Sources we ruled out

| Source | Why |
|---|---|
| Y Combinator's directory, and unofficial copies of it | [Its terms](https://www.ycombinator.com/legal/) forbid commercial use without permission [H] |
| LinkedIn pages | Its rules forbid automated activity. See `docs/research/market.md` |
| Crunchbase on standard terms | [Showing or passing on the data](https://data.crunchbase.com/docs/terms) needs to be written into the order form [H] |

## How it works, end to end

| # | Step | Done by | Result | Stops when |
|---|---|---|---|---|
| 1 | Describe the target customer | A person, helped by `onboarding.readSite` | `IcpProfile` | No target set |
| 2 | Collect hiring posts | `signals.collect` | `SignalEvent` | Source is down or over its limit |
| 3 | Remove duplicates, staffing companies and old posts | `signals.collect` | Clean signals | Post is too old |
| 4 | Match to the target | `signals.match`, `signal.judge` | `Lead` with a score and reasons | Company does not fit |
| 5 | Confirm the company's domain and size | `enrich.company` | `Company` | Domain is not confirmed |
| 6 | Find the right person | `enrich.person` | `Person` | Nobody matches the role |
| 7 | Verify the email | `email.verify` | Valid, or not sendable | Anything other than valid |
| 8 | Research | `research.lead` | `Fact` rows | No sourced fact |
| 9 | Draft | `draft.message` | `Draft` citing facts | A claim has no fact |
| 10 | Approve | A named person | `Approval` | Rejected |
| 11 | Send | `send.message` | `Message` | Any send check fails |
| 12 | Read the reply | `inbox.sync` | Sequence stops | |

### Rules for each record

- **Two dates, always.** `posted_on` is when it happened. `collected_at` is when we saw it. Never write "just posted" from the second one.
- **Unknown stays unknown.** Do not guess a size, a domain or an email.
- **One event once.** Use the job system's own post ID as part of the duplicate check, so a second run adds nothing.
- **Check again before drafting.** If the post is gone, the draft cannot mention it as open. A closed post does not mean somebody was hired.
- **Suppression wins.** A suppressed person who is found again stays suppressed.

## Worked example

The company and posts are real, from the collected data. The person is synthetic. **Nobody has been contacted.**

**1. Target.** Software companies with a small sales team that are hiring for sales now.

**2. Signal.** Two rows from the hiring signals file:

| Company | Post | Place | Posted | Source |
|---|---|---|---|---|
| Haast | [Founding Sales Development Representative](https://jobs.ashbyhq.com/Haast/98d86841-9ff3-4081-a337-0caa3a7b32ae) | New York Office | 4 November 2026 | Ashby API |
| Haast | [Enterprise Account Executive](https://jobs.ashbyhq.com/Haast/1e717867-fa2f-479e-ae45-295fdb270e66) | New York Office | 3 November 2026 | Ashby API |

**3. Why it was marked.** A founding sales role, 49 days old, at a company with 3 open jobs. Two of the three are in sales.

**4. What is still unknown.** Website, headcount, and who runs sales. The lead stops here until a provider or a person confirms the website.

**5. Person.** Synthetic Person 001, Head of Sales, `nobody@synthetic.invalid`, verified on a stated date.

**6. Facts we may use:**

| Fact | Source | Seen |
|---|---|---|
| Lists a Founding Sales Development Representative role in New York | The post above | 23 December 2026 |
| The post names HubSpot and Salesforce | The same post | 23 December 2026 |

**7. A draft that passes:**

> You have a founding SDR role open in New York. Who is finding accounts to contact until that person starts?
>
> Revora watches for companies with a reason to buy, and drafts a message for you to approve. Worth a look?

**8. Drafts that fail:**

| Sentence | Why |
|---|---|
| "Congratulations on hiring your first salesperson" | The post does not say first, or that anyone was hired |
| "I know your team is struggling with pipeline" | No source |
| "Since you use HubSpot" | The post names it. That does not prove they use it |
| "We will book you ten meetings a month" | We promise no results |

## Personal data and sending law

This is not legal advice. The working rules are in `docs/08-security-and-compliance.md`, and a lawyer has not reviewed them yet.

- **UK.** The regulator says email marketing consent rules do not cover companies, but [data protection rules still apply to a named person](https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/business-to-business-marketing/), and sole traders are treated as individuals. The right to object to marketing is absolute. [M]
- **Gmail.** Google asks bulk senders to stay [below 0.1 percent spam reports](https://support.google.com/a/answer/14229414), and above 0.3 percent they lose access to help with delivery problems. [M]
- Real people's details never go into this repository, tests or prompts.

## What to do next

| # | Task | Who | When |
|---|---|---|---|
| 1 | Open the companies file, filter `review_first` to `yes`, and mark each of the 47 good, bad or unsure with a reason | A founder | Now. No tools needed |
| 2 | Use those reasons to correct the age limit, the 40 job limit and the title rules | Founder and engineer | After 1 |
| 3 | Email FullEnrich, People Data Labs and Hunter with the questions below | A founder | Before 25 January |
| 4 | Test TheirStack's free plan on the same target. Compare it with this list | Engineer | Before 25 January |
| 5 | Decide question 3 in `docs/10-open-questions.md` | Founders | 25 January, when area 14 starts |
| 6 | Get legal advice on job board reading at scale and on cold email | A founder | Before the first outside workspace |
| 7 | Build `signals.collect` with the chosen source behind an interface | Engineer | Area 14, 25 to 29 January |
| 8 | Add contact finding and email checks | Engineer | Area 15, 1 to 5 February |

**Questions for every provider:**

1. May we show your data to our paying customers inside our product?
2. May we store it, and for how long after we cancel?
3. May we use a result for more than one customer?
4. May our software use it to write email drafts with an AI model?
5. Where does the personal data come from, and how do you pass on deletion requests?
6. What do we pay when you find nothing?

**Measure before buying more:** the share of leads a founder marks good, the share with a confirmed website, the share with a valid email, and the cost of one good lead.

## Collect again by hand

These need no key. Replace the last part with the company's name on its job board. Wait a second between requests.

```
https://api.ashbyhq.com/posting-api/job-board/Haast
https://boards-api.greenhouse.io/v1/boards/browserbaseinc/jobs
https://api.lever.co/v0/postings/Sprinto?mode=json
```

| Field we keep | Ashby | Greenhouse | Lever |
|---|---|---|---|
| Title | `title` | `title` | `text` |
| Date posted | `publishedAt` | `first_published` | `createdAt`, in milliseconds |
| Place | `location` | `location.name` | `categories.location` |
| Link | `jobUrl` | `absolute_url` | `hostedUrl` |

In Greenhouse, do not use `updated_at` as the date posted. It changes on any edit. In Ashby, skip posts where `isListed` is false.
