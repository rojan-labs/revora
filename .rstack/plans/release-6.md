# Plan: Release 6, "Polish"

23 August to 17 September 2027. No new features. Every hour goes into making what exists faster, clearer and better finished. A change that adds a row to the product map is refused in this release, however small.

## Predicate

1. Every screen in the app and every page of the website has passed the `design-eng` review pass and the `design-reviewer` agent, with screenshots at 320, 390, 768 and 1440 in light and dark filed in `.rstack/qa/release-6/`.
2. Every entry in the founder's design learning log and `docs/design-learning-log.md` has been walked against every screen.
3. Performance budgets hold: initial script 250 kB gzip, any lazy chunk 60 kB, a list of 10,000 rows scrolls without a dropped frame on a mid-range laptop, every procedure the app calls on load answers in under 200 ms at the 95th percentile on the seeded dataset.
4. An accessibility pass to WCAG 2.2 AA on every screen: keyboard, focus, contrast, screen reader labels, reduced motion.
5. A new person reaches their first approved message in under 10 minutes from sign-up, measured with five people who have never seen the product.
6. **End to end:** every end-to-end test from Release 1 to 5 passes, and one full walk of the whole product, signal to won deal, with every autonomy level, is recorded and filed in `.rstack/qa/release-6/`.
7. Zero known bugs of high severity. Every medium one has an owner and a date.

## Areas

| # | Area | What happens |
|---|---|---|
| 1 | Audit | `design-eng` motion scan, viewport audit and break pass over every screen. `/qa` exploratory pass per area. One list of findings, ranked |
| 2 | Speed | Query plans and indexes, payload sizes, route loaders, virtual lists, bundle splits, worker throughput |
| 3 | Motion | Every transition on the shared scale. Remove any that explain nothing. The agent's working states choreographed |
| 4 | States | Every loading, empty, error and long-content state reviewed with real worst-case data. Every illustration redrawn if it falls short of the set |
| 5 | Icons | The custom set reviewed as one family at 16 and 24, light and dark |
| 6 | Copy | Every label, error and empty state through `better-writing`. No hype, no dashes, no blame |
| 7 | Onboarding | Predicate 5. Cut steps until it passes |
| 8 | Accessibility | Predicate 4 |
| 9 | Website | Product demos with Stageshow, real screenshots, performance and SEO pass |
| 10 | Docs and help | A help centre from the questions the users of Releases 1 to 5 asked |

## Rule for this release

If it changes what the product does, it waits. If it changes how well the product does it, it is in.
