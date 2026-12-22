---
paths:
  - "apps/website/**"
---

# Website rules

**Every UI change runs the `design-eng` skill first.** See `design.md`.

`apps/website` is the marketing site: Next.js App Router. It sells the product honestly and loads fast. Source for pages: `docs/02-product-map.md` section K.

## Structure

- Static where possible. A page is a server component rendered at build time. Client components only for what moves or responds: the theme switch, a demo, a form.
- No shared code with the product except `@revora/ui` tokens and illustrations. No tRPC client, no `@revora/db`, no `@revora/shared` business schemas. The site must build and deploy without the API.
- The one place that reads the environment is `src/config/env.ts`.
- A form that reaches us (demo request, waitlist) posts to one server action with validation, a rate limit and a honeypot.

## Design

- One font family for display and body. Tokens from `@revora/ui`.
- A theme switch: light and dark, saved, follows the system until the person picks, no flash on load.
- Show the real product, flat and annotated with short callouts. Never a tilted mockup, a device frame or a 3D render.
- Illustrations are our own SVG scenes in `apps/website/src/illustrations`, in the house style.
- Compose from the content. No rows of identical cards, no bento grid as a template, no boxed stat strip, no logo marquee.
- No announcement pill, no gradient text, no glowing blobs, no scroll fade-in on every section.
- Buttons name the action: "Start free trial", "See pricing". Never "Get started" or "Learn more".

## Honesty

- No fake logos, no fake testimonials, no invented numbers. A customer logo needs written permission. A number needs a source we can show.
- No section is better than a made-up one. Leave "trusted by" out until it is true.
- Follow `claims-and-wording.md`. No promise of meetings, replies, revenue or deliverability.
- Comparison pages (R5) state only what we can cite, with the date checked.
- Pricing on the site matches the billing code. One source of plan data.

## SEO basics

- Every page has a unique title and description, a canonical URL, Open Graph and Twitter tags with a real image.
- `sitemap.xml` and `robots.txt` are generated. Legal and app routes are excluded where they should be.
- One `h1` per page. Headings in order. Sentence case.
- Structured data where it is true: organisation, product, FAQ.
- Images have `width`, `height` and `alt`. Decorative ones have empty `alt`.

## Performance budget

| What | Budget |
|---|---|
| First load script on any page | 110 kB gzip |
| Largest Contentful Paint on a mid-range phone | under 2.5 s |
| Layout shift | under 0.1 |

- Fonts are self-hosted and preloaded. No font CDN.
- No third-party script without a founder's approval. Analytics is one script, loaded after the page is usable, and it sets no cookie before consent where the law asks for it.
- Images are sized to how they are shown and lazy below the fold. A demo that autoplays renders its last state on the server and starts when it scrolls into view.

## Accessibility

Keyboard reachable, visible focus, 4.5:1 contrast in both themes, reduced motion respected, forms labelled with errors announced.

## Done means

Screenshots of every changed section at 320, 390, 768 and 1440, in light and dark. A build, and the budget checked.
