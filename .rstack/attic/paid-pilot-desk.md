---
id: paid-pilot-desk
title: Done-for-you meetings pilot, sold before any code
status: killed
appetite: M              # one week of build for the internal toolkit, unlocked only at rung 3
rung: 6                  # evidence ladder, 1 paid ... 6 complimented
input_metric: paid pilot deposits
opened: 2026-12-21
review_on: 2027-01-22
owner: rjach and co-founder
snapshots: []            # links to .rstack/snapshots/*.md
---

## Job
The founder of a 5 to 30 person service firm is trying to get first meetings with companies that need work done now, when referrals slow down. Today they send untimed cold email from an Apollo list or pay a lead-gen agency a retainer, which fails because nothing in the list says the company needs anything this month, and the message reads like every other agency's pitch.

This job line is a guess. Nobody in that seat has told us this yet. The request that opened this bet was "build a sales agent like Explee and Gojiberry, then a whole sales OS", which is a solution. Traced back, the job under it is "get meetings with buyers who are ready, without hiring a salesperson". The who is the open part. Discovery compares three groups we can reach: service firms, B2B SaaS founders, small sales teams.

## Evidence
Current rung: 6, complimented. Two founders agree with each other. No customer has told us a story, given time, or paid.

What we do have is proof that the category sells, which is not proof that our version does.
- 2026-12-21 [Dealroom](https://dealroom.co/news/180357-gojiberry-raises-4m-seed-after-hitting-5m-arr-in-its-first-year/), [TechFundingNews](https://techfundingnews.com/gojiberry-4m-seed-ai-sales-agent-us-expansion/): Gojiberry reports about $5M ARR, about 4,000 customers at $99/mo, a team near 15, and a $4M seed on 2026-12-09. Company-reported, unaudited. Their starting customer was "founders at 20-person SaaS companies about to hire their first SDR".
- 2026-12-21 [ARR Club](https://www.arr.club/signal/gojiberryai-hit-nearly-5m-arr-14-months-after-starting-from-zero): Gojiberry's founders say a "6-slide ugly deck" sold the "first $10K before a single line of code". Before that they spent a month on a CRM note-taker and dropped it after "tens and tens" of conversations found no "urgency of buying".
- 2026-12-21 [TestingCatalog](https://testingcatalog.com/explee-launches-autogtm-ai-agent-for-outbound-sales/) (sponsored post): Explee AutoGTM charges about $0.03 per email with no subscription. Sending is priced like a commodity.
- 2026-12-21 [TechCrunch](https://techcrunch.com/2025/04/09/artisan-the-stop-hiring-humans-ai-agent-startup-raises-25m-and-is-still-hiring-humans) and reporting on 11x: a former 11x employee put customer loss at 70 to 80 percent in 2025, and Artisan's CEO called first-generation AI SDRs "relatively high churn". Buyers have been burned by agents that send more and book little.
- 2026-12-21 founder answers: we can reach SaaS founders, agencies and dev shops, and small sales teams within a week. Neither of us has run outbound for real. Both full-time, both build and sell.

Why service firms are the lead guess: Gojiberry already owns the SaaS founder with 4,000 customers and fresh money. One new client is worth $5,000 to $50,000 to a dev shop by vendor estimates, so a single meeting carries more value than it does for a $99/mo SaaS. Their buyers often are not active on LinkedIn, which is where Gojiberry looks. All three reasons are desk logic and discovery can overturn them.

Cheapest next test to climb one rung: 12 story interviews, 4 per group, by 2027-01-02, using `.rstack/discovery/2026-12-21-interview-guide.md`. Threshold: at least 5 of 12 describe paying for a tool or service to get meetings in the last 12 months and being let down by it, with at least 3 of those in one group. That moves the bet to rung 4 and picks the group. Fewer than 3 in every group means the people we can reach do not have this problem badly enough, and we change the group or stop.

The test after that is the one that counts: sell the pilot by hand. Rung 1 on a deposit.

## Score
RICE. Reach 30 firms pitched in the window, which is a number we control and not market data, because we have none. Impact 3, since this bet decides whether there is a company. Confidence 50 percent on the form, and my real number is lower, so treat this as a moonshot. Effort 30 person-days. Score 1.5. The number only becomes useful when a second bet exists to compare against.

- Delight: a qualified meeting appears on the founder's calendar and they wrote nothing.
- Hard to copy: no, not on day one. Anyone can sell this service. It gets harder to copy only if delivery leaves us with data nobody else has, which signals led to held meetings for which kind of firm.
- Margin: bad at first. Hand delivery is maybe 10 hours per customer per week. Every step we automate improves it, and the hours log tells us which step to automate first.

## Press release
**Revora books qualified first meetings for service firms and charges only for the ones that happen**

For founders of small software, design and marketing firms who win clients by outreach and have no salesperson.

Referrals slow down and the pipeline empties. The usual fix is a bought list and a thousand cold emails that look like every other agency's, or a retainer paid to someone who reports on emails sent. Revora watches for companies showing a need this month, such as a funding round, a hiring post for the skill you sell, or a product launch. It researches each one against your past projects, drafts a short first message you approve in one click, and handles replies until a meeting is on your calendar. You pay per qualified meeting held.

"I approved eleven messages on Monday and had three calls booked by Friday with companies that were already hiring for what we do." This is the quote we hope to earn. Nobody has said it.

Start with a 30-day pilot. Four qualified meetings or your money back for each one we miss.

Tweet test: Dev shop founders, you sent 1,000 cold emails last quarter and got 2 calls. We find the 40 companies hiring for your stack this week, write the first message from your own case studies, and you pay only when the meeting happens.

Is it boring? The pay-per-meeting part is not, and the 11x and Artisan churn stories are why. The "watches for signals" part is what every tool in this market says. If discovery shows buyers do not care how leads are found, cut that sentence and lead with the guarantee.

## Pitch
**Appetite:** M, decided before the sketch. One week to build the internal toolkit that makes hand delivery bearable. Locked until at least one deposit is paid.
**Solution:** not shaped yet. `/spec` runs after the first deposit.
**Rabbit holes:** to be listed at `/spec`. Known already: building our own sending system, automating LinkedIn, building a CRM.
**No-gos:** no app or login before stage 3. No LinkedIn automation on a customer's account. No promise of volume. No more than 5 pilots at once.
**Acceptance:** written at `/spec`.

## Bet
Hypothesis: at least 3 of 30 pitched firms in the chosen group, 10 percent, pay a pilot deposit of $300 or more by 2027-01-22.
Primary metric: paid pilot deposits = count of distinct firms whose money has cleared, segment is the group chosen on 2027-01-04, baseline 0, target 3, window 2027-01-05 to 2027-01-22, source is the payment provider's record.
Counter-metric: price must not fall below $300. A free pilot or a deposit under $300 counts as zero. Open pilots must not pass 5.
Kill criterion: if paid deposits are under 3 by 2027-01-22 after at least 30 pitches, stop selling this offer to this group. If we made fewer than 30 pitches the verdict is INCONCLUSIVE, because that is an effort miss and tells us nothing about demand.
Prediction: 2 deposits, 80 percent interval 0 to 5, confidence of passing 30 percent.

Provisional offer, to be rewritten from interview stories on 2027-01-04: $500 deposit, 4 qualified meetings held in 30 days, $125 back for each one short.

Checkpoint prediction for 2027-01-04: 6 of 12 interviews contain a paid-and-let-down story, 80 percent interval 3 to 9, confidence of reaching 5 is 60 percent.

### Tracker
| date | firm | group | pitched | outcome | amount |
|---|---|---|---|---|---|

## Pre-mortem
Not run. `/premortem` runs after the offer is written on 2027-01-04.

## Pricing
Not run. `/price` runs after the first three pilots report what a meeting was worth to them.
Value metric guess: qualified meeting held.
WTP evidence: none. Rung 6.

## Launch
Not run. There is nothing to launch before stage 3.

## Readout

## Verdict

## Log
- 2026-12-21 opened at rung 6. Routed to `/discover`. Interview guide written. Elephant logged: runway was never stated.
- 2026-12-21 closed by founder decision the same day, before any test ran. Founder words: "dont give any for interview, research and pave the plan". Status set to killed. No evidence was gathered for or against the job line. Lesson: the founders chose to build the full OS first; the hand-sold pilot was never tried, so its prediction rows stay unscored and void. Replaced by `.rstack/bets/os-release-1.md`.
