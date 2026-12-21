---
name: add-icon
description: Add a custom icon as an SVG file to Revora's own icon set in packages/ui/src/icons. Use for any product noun or action (signal, lead, sequence, approval, mailbox, agent and the like) and whenever lucide has no icon for the shape. The logo and the agent mark live in packages/ui/src/brand.
---

# Add a custom icon

Revora draws its own icons for its own nouns. lucide covers generic shapes only: arrows, chevrons, close, search, settings, plus.

## 1. Check what exists

Look in `packages/ui/src/icons/index.ts`. Reuse before drawing. One noun has one icon everywhere.

## 2. Draw it as part of the family

- `viewBox="0 0 24 24"`, drawn inside a 20 by 20 area.
- `fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"`.
- Same corner radius, same optical weight and same level of detail as its neighbours. Open two existing files and match them.
- One idea per icon. It must read at 16px.
- No `width`, `height`, `class`, `id`, `style`, fixed colours, `<script>`, external references, embedded images or text.
- Under 1 kB. Simplify paths until it is.

## 3. Create the file

`packages/ui/src/icons/<name>.svg`, lower case with hyphens, named for what it shows (`signal-hiring`), not where it is used. Export it from `packages/ui/src/icons/index.ts` in alphabetical order.

## 4. Use it

```tsx
import { SignalHiring } from '@revora/ui/icons';

<SignalHiring aria-hidden="true" className="size-4" />
```

Size with `size-*`, colour with `text-*`. A decorative icon gets `aria-hidden="true"`. An icon that is a button's only content needs `aria-label` on the button.

## 5. Check

`pnpm check`. Then look at it on the `/kitchen` icon sheet beside the rest of the set at 16 and 24, in light and dark. If it looks heavier, lighter or more detailed than its neighbours, redraw it.

## Never

Paste SVG markup into a component. Use an emoji or an image as an icon. Bring in an icon package. Use a sparkles icon for anything the agent does.
