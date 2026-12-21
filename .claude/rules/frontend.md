---
paths:
  - "apps/app/**"
  - "apps/admin/**"
  - "packages/ui/**"
---

# Frontend rules

**Every UI change runs the `design-eng` skill first.** No exception for a small change. See `design.md`.

Stack: Vite, React 19, TanStack Router and Query, tRPC through `@trpc/tanstack-react-query`, Tailwind CSS 4, Radix primitives with shadcn patterns, `motion`, TypeScript. Applies to `apps/app`, `apps/admin` and `packages/ui`. The goal is an app that feels instant and looks as considered as Linear or Notion. `docs/07-design-system.md` holds the design decisions.

## Libraries

- Routing: TanStack Router. Server state: TanStack Query through the tRPC client. Tables, forms and long lists: TanStack Table, Form and Virtual, installed when first needed.
- Components: `@revora/ui`. They are our code. Edit them to fit. A component one app needs that the other could use goes in `@revora/ui`.
- **No native form controls.** No `<select>`, `<input type="date">`, `<input type="checkbox">` or `<input type="radio">`. No raw `<input>` or `<textarea>` in an app. Use `Select`, `Combobox`, `DatePicker`, `Checkbox`, `Switch`, `SegmentedControl`, `Input` and `Textarea` from `@revora/ui`.
- **Never make a person type an ID.** Pick the record by name from a `Combobox`.
- Animation: `motion`, through the shared transitions in `@revora/ui`.
- **Nothing else.** No other UI kit, animation library, date library, state manager, HTTP client, utility belt or chart library. See `dependencies.md`.

## Structure

```
packages/ui/src/components/     the design system
packages/ui/src/icons/          custom icon SVG files
packages/ui/src/illustrations/  SVG pictures for empty and error states
packages/ui/src/styles/         tokens
apps/app/src/routes/            one file per screen (file-based routing)
apps/app/src/components/        components only this app needs
apps/app/src/lib/               tRPC client, query client, helpers
```

A route file wires the screen: its data, its states, its layout. Import with `@/`. No `../../`.

## Data

- Every API call goes through the tRPC client. **Never call `fetch`.** Never build a URL to the API by hand.
- Every read is a query from the tRPC query options. **Never load data in an effect.** Never copy server data into component state.
- A route that needs data loads it in the route `loader` with `queryClient.ensureQueryData`, so it starts on hover, before the click.
- After a mutation, invalidate the smallest set of keys that changed. Never invalidate everything.
- Lists use the cursor the procedure returns. Never load "all" of anything. Lists that can pass 100 rows are virtualised.
- Forms validate with the same schema from `@revora/shared` the procedure uses.
- When a record carries the state of a background job (research, a draft, a send, a sync), show it: waiting and running with our mark, failed with the reason in plain words. Poll with `refetchInterval` while it waits or runs, and stop when it ends.

## States

Every screen and every data region handles all of these. A screen without them is not finished.

| State | What the person sees |
|---|---|
| Loading | Our own mark: `Loader` in a button or field, `LoadingState` for an area, at the size of what it stands for. No generic spinner, no grey skeleton blocks, no layout jump when data arrives |
| Empty | `EmptyState` with an illustration, what would appear here, and the way to add one |
| Error | `ErrorState` with an illustration and a retry. Never the raw error message |
| No access | `NoAccessState` with an illustration |
| Not found | `NotFoundState` with an illustration |

**Every empty, missing or failed state shows an illustration.** A blank area or a bare line of text is a defect.

## Icons and illustrations

- Custom icons are SVG files in `packages/ui/src/icons`. Illustrations are SVG files in `packages/ui/src/illustrations`. Add them with the `add-icon` and `add-illustration` skills.
- lucide-react only for generic shapes: arrows, chevrons, close, search, settings. The product's own nouns use our set.
- Never paste SVG markup into a component. Never an emoji as an icon. Never a sparkles icon for AI.
- Decorative icons get `aria-hidden="true"`. An icon that is the only content of a button needs an `aria-label` on the button.

## Styling

- Tailwind classes with the role tokens in `packages/ui/src/styles/theme.css`. Never a raw colour, never a style object, never a CSS file per component.
- Join classes with `cn()` from `@revora/ui`.
- One font family, self-hosted. Mono only for code, IDs and numbers in tables. Never a font CDN.
- Works from 320px wide. Controls are 32 dense, 36 default, 44 on touch.
- Animate only `opacity` and `transform`, 150 to 250 ms. Respect reduced motion.
- Every screen works in light and dark.

## Performance budget

Checked by `pnpm size`. Raising a budget needs a founder's approval.

| What | Budget (gzip) |
|---|---|
| Initial script | 250 kB |
| Initial style | 15 kB |
| Any lazy chunk | 60 kB |

- Every route is its own chunk. Anything heavy that is not needed at first paint loads lazily: the composer, charts, the board, large dialogs.
- No work at module top level. No large constant tables in the initial chunk.
- Do not memoise by default. Measure, then fix the cause.
- Keep state as low in the tree as it can live. A keystroke must not re-render a table.
- Timers, listeners and subscriptions are cleaned up. A tab left open all day must not grow.

## Accessibility

- Everything reachable and usable with a keyboard, with a visible focus ring. The shortcuts in `docs/07-design-system.md` work.
- Form fields have labels. Errors are tied to their field and announced.
- Text reaches 4.5:1 contrast, in light and dark. Colour is never the only signal.
- Sending, deleting and disconnecting ask for confirmation and name what will happen.

## Security

- The app holds no secrets. Anything in `apps/app` is public.
- No tokens or personal data in `localStorage`, `sessionStorage`, URLs or the page title. Appearance preferences are the one thing kept in browser storage, through one module in `@revora/ui`.
- Never render user, prospect or model text as HTML. Inbound email goes through the sandboxed viewer.
- What a person may do is decided by the API. A permission check in the app only hides what would be refused anyway.

## Text

Plain words, no hype, no exclamation marks, no em dashes or en dashes. Follow `claims-and-wording.md`.
