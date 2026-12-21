# Design system

The founders' bar is Linear and Notion. The founder's words: "I don't like primitive type of UI designs", "the UI should look complete modern", "custom illustrations, icons and things like that as a custom SVG".

Every UI change goes through the `design-eng` project skill, which loads the founder's global design-eng skill and its learning log. This file holds what is specific to Revora.

## Direction

| Decision | Value |
|---|---|
| Personality | Calm, exact, quick |
| Density | Dense tool in lists and the inbox, comfortable in settings and onboarding, marketing on the website |
| Reference | Linear for structure, speed and keyboard use. Notion for warmth, empty states and illustration |
| Accent | One accent, cobalt. Status colours only ever mean status |
| Font | One family for display and body, Geist Variable, self-hosted. Geist Mono only for code, IDs and numbers in tables |
| Themes | Light and dark, both designed. The choice is saved, follows the system until the person picks, and never flashes on load |

## Tokens

Role names only. Components never see a raw colour. The values live in `packages/ui/src/styles/theme.css`.

```css
:root {
  --bg: #FAFAF8;            /* warm off-white canvas */
  --bg-subtle: #F3F3F0;     /* sidebar, wells */
  --surface: #FFFFFF;       /* cards, popovers, inputs */
  --surface-hover: #F5F5F2;
  --border: rgb(20 20 15 / 0.08);
  --border-strong: rgb(20 20 15 / 0.14);
  --text: #18181B;
  --text-2: #52525B;
  --text-3: #71717A;
  --accent: #2450E6;
  --accent-hover: #1C3FC0;
  --accent-fg: #FFFFFF;
  --accent-subtle: #ECF0FF;
  --accent-ink: #1B3BB5;    /* accent-coloured text, passes 4.5:1 */
  --danger: #D92D20; --warning: #B54708; --success: #067647; --info: #175CD3;
  --ring: color-mix(in oklab, var(--accent) 55%, transparent);
}
[data-theme="dark"] {
  --bg: #0C0C0D; --bg-subtle: #121214; --surface: #17171A; --surface-hover: #1D1D21;
  --border: rgb(255 255 255 / 0.08); --border-strong: rgb(255 255 255 / 0.14);
  --text: #EDEDED; --text-2: #A1A1A6; --text-3: #7C7C82;
  --accent: #6384FF; --accent-subtle: rgb(99 132 255 / 0.14); --accent-ink: #9DB2FF;
}
```

| Scale | Values |
|---|---|
| Spacing | 4px grid: 4, 8, 12, 16, 24, 32, 48, 64 |
| Radius | 6 for small chips, 8 for controls, 12 for cards and popovers, 16 for sheets and dialogs |
| Control height | 32 dense, 36 default, 44 on touch |
| Type | 13 body in dense UI, 14 body elsewhere, 12 meta, 16 section title, 22 page title with tight tracking. Tabular numbers for every number and date |
| Shadow | None on resting surfaces. One soft shadow for things that float. The primary button has a 1px darker bottom edge and a faint inner top highlight so it reads as a physical key |
| Motion | 150 to 250 ms, opacity and transform only, from the shared transitions. Respects reduced motion |

## The shell

- One frame. A sidebar with the workspace switcher at the top, search and command menu on ⌘K, the places, and the person's menu at the bottom. It collapses to icons with tooltips and becomes a sheet on phones.
- No top navigation bar. Each page has a 48px header with breadcrumbs and the page's one primary action.
- Lists open records in a side panel first, a full page on a second click or Enter. The person never loses their place in a list.
- Everything has a keyboard path. `G` then a letter goes to a place. `C` creates. `E` approves in the approval queue. `?` shows the shortcuts.
- Group with space first, then a background step, then one soft container. Rules only between rows of real tabular data.

## Components

They live in `packages/ui` and are ours to edit. Every control has its rest, hover, press, focus, pending, disabled and done states designed, not defaulted.

Needed for Release 1: Button, IconButton, Input, Textarea, Select, Combobox, DatePicker, Checkbox, Switch, SegmentedControl, Tabs, Tooltip, Popover, Menu, Dialog, Sheet, ConfirmDialog, Toast, CommandMenu, Sidebar, AppFrame, PageHeader, Table with virtual rows, List, SidePanel, Avatar, Badge, StatusChip, Kbd, EmptyState, LoadingState, ErrorState, Loader (our mark), Composer (message editor with variables), Timeline, Board (pipeline columns), Sparkline and Chart wrappers for real data only, CopyKey.

No native select, date input, checkbox or radio. No raw `<input>` in an app.

## Icons

- A custom icon set of our own in `packages/ui/src/icons/*.svg`, drawn on a 24 grid with a 1.75px stroke, round caps and joins, `currentColor`. It covers the product's own nouns: signal, lead, sequence, approval, inbox, meeting, deal, agent, mailbox, warm-up, enrichment, ICP, and each signal type.
- lucide-react for generic shapes such as arrows, chevrons, close, search, settings. Its stroke is set to 1.75 so the two sets sit together.
- Never an emoji, never pasted SVG markup, never a sparkles icon for AI. The agent has its own mark.

## Illustrations

- Custom SVG files in `packages/ui/src/illustrations/*.svg`, one house style: `viewBox="0 0 240 180"`, 2px outlines in `currentColor`, surfaces in `var(--surface)`, one accent in `var(--accent)`, quiet detail at 20 percent opacity. They follow the theme.
- A few hand-drawn marks are welcome: a circled word, an arrow, an underline, drawn as SVG paths. Never a script font outside a short annotation.
- Every empty, loading-too-long, error, no-access and not-found state has one. A blank area is a defect.
- The website has its own larger scenes in `apps/website/src/illustrations`, in the same style. The product is shown flat and annotated, never as a tilted mockup or inside a device frame.

## Motion and effects

Use the recipes in the design-eng skill, not new inventions.

| Need | Source |
|---|---|
| Timing, easing, choreography | design-eng, Emil Kowalski section |
| Modal, dropdown, panel, page, number, skeleton, streaming text | design-eng, transitions.dev recipes |
| The agent thinking, a draft streaming in, a highlight on the row being worked | design-eng, Libraries.dev effects, used once per screen at most |
| Product demos on the website | design-eng, Stageshow |
| Layout, spacing and type review | design-eng, Taste Skill and the Jakub Krehel review skills |

## Never

- Purple or blue gradients, gradient text, glowing blobs, glass on cards, neon on black.
- Rows of identical cards with an icon in a tinted circle. Bento grids as a template. Boxed stat strips.
- Decorative numbering such as "01 / Features". Em dashes or en dashes in interface copy.
- Hard black 1px rules, square 4px controls, flat boxed panels. Stacks of full-width separators.
- A generic spinner or grey skeleton blocks. Loading is our mark at the size of what it stands for.
- Fake logos, fake testimonials, fake numbers, device mockups.
- Title Case headings. "Get started" and "Learn more" as button labels.

## Done means

Screenshots of every changed screen at 320, 390, 768 and 1440 wide, in light and dark, with the longest real content and with none. Keyboard only through the main action. The pre-ship checklist in the design-eng skill walked item by item. The founder's learning log walked entry by entry.
