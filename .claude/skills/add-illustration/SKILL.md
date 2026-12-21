---
name: add-illustration
description: Add a custom SVG illustration for an empty, error, no-access, not-found or onboarding state in packages/ui/src/illustrations, or a larger scene for the website in apps/website/src/illustrations. Use whenever a person would otherwise see a blank area, and when a marketing section needs a picture that is not a product shot.
---

# Add an illustration

Every state with nothing to show gets a picture, a title, a reason and a next step. This skill is for the picture.

## 1. Reuse first

Look in `packages/ui/src/illustrations/index.ts`. Draw a new one only when the state has its own meaning a person should recognise at a glance: no signals yet, inbox clear, no mailbox connected, approvals all done, a failed sync.

## 2. Draw it in the house style

Open two existing files and match them.

- `viewBox="0 0 240 180"` in the app, `0 0 480 360` on the website. `fill="none"`, round caps and joins.
- One object that says what is missing or what just happened, a soft ground shadow, two or three small accents. Calm, not cute. No people, no faces, no text.
- Outlines: `stroke="currentColor"` at 2px.
- Surfaces: `fill="var(--surface, #fff)"`.
- The one accent: `var(--accent, #2450E6)`. For failures only: `var(--danger, #D92D20)`.
- Quiet detail: `currentColor` with `opacity=".2"`.
- A hand-drawn mark is welcome where it helps: a circled item, an arrow, an underline, as a slightly uneven path. One per picture.
- No `width`, `height`, `class`, `id`, `style`, `<script>`, external references or embedded images.
- Under 4 kB.

Colours come from the theme variables so the picture follows light and dark. A fixed colour appears only as the fallback inside `var()`.

## 3. Create the file

`packages/ui/src/illustrations/<state>.svg`, named for the state (`no-signals`), not the screen. Export it from the folder's `index.ts` in alphabetical order.

## 4. Use it

```tsx
<EmptyState
  illustration={NoSignalsIllustration}
  title="No signals yet"
  description="Signals appear here when a company in your ICP shows a reason to buy."
  action={<Button>Add a signal source</Button>}
/>
```

The title says what is the case. The description says why and what happens next. The action is the one thing to do. No blame, no jokes, no exclamation marks.

## 5. Check

`pnpm check`. Look at it in light and dark and at 320px wide. The screen's test asserts the illustration, title and action in that state.
