---
name: responsive-html-layout
description: Determine responsive HTML layout for desktop and mobile views in this Tailwind v4 static site using industry best practices (mobile-first, fluid grids, touch targets, accessibility). Use when adding or changing sections, pages, or components.
---

# responsive-html-layout

Use this skill when deciding or changing the layout of any HTML in `ynwd.github.io`: home, posts, about, or new pages. It covers how to choose between single column, multi-column, flex, grid, and responsive utilities for desktop and mobile, following industry best practices.

## Core principle: mobile-first

Write base styles for the smallest screen first. Add responsive prefixes (`sm:`, `md:`, `lg:`) only to enhance larger screens. Never write desktop styles first and override downward.

- Base (no prefix) = mobile (320px+).
- `sm:` = 640px+ (large phones / small tablets).
- `md:` = 768px+ (tablets).
- `lg:` = 1024px+ (laptops).
- `xl:` = 1280px+ (desktops).
- `2xl:` = 1536px+ (large desktops).

Use custom arbitrary breakpoints only for content-driven needs, e.g. `min-[360px]:grid-cols-2` for a two-column grid that only fits above 360px.

## Container and page shell

- One shared shell on every page: `min-h-screen` body, decorative backdrop, `main` centered column.
- Page column: `mx-auto max-w-2xl px-5 py-10 sm:px-6 sm:py-14`. Keep content inside this column; do not add floating controls.
- Prefer `max-w-*` over fixed widths. Never use `w-[px]` for layout containers.
- Use `mx-auto` to center; avoid absolute positioning for layout.

## Choosing a layout pattern

| Need | Use |
|---|---|
| Single vertical stack | `flex flex-col` or default block flow |
| Row of items, wrap allowed | `flex flex-wrap items-center gap-*` |
| Equal columns | `grid grid-cols-1 ... sm:grid-cols-2 lg:grid-cols-3` |
| Sidebar + main | `grid grid-cols-1 lg:grid-cols-[minmax(0,1fr)_16rem]` |
| Masonry / uneven | avoid; use CSS columns only if needed |
| Component-level responsiveness | container queries (`@container`) |

Rules:
- Prefer CSS Grid for two-dimensional layouts (rows + columns).
- Prefer Flexbox for one-dimensional alignment (nav bars, button rows).
- Add `min-w-0` to flex children that contain truncated text.
- Add `shrink-0` to icons and fixed-size elements.
- Use `gap-*` instead of margins between siblings.

## Responsive grid patterns (Tailwind)

- Feed/list rows: single column, full width (`flex items-center justify-between gap-4`).
- CTA buttons: `flex flex-col gap-2 sm:flex-row sm:justify-end`.
- Always start at `grid-cols-1`; increase columns only at breakpoints where content still reads well.

## Typography

- Scale with breakpoints: `text-sm sm:text-base`, `text-2xl sm:text-3xl`.
- Headings: `text-2xl font-semibold tracking-tight sm:text-3xl`.
- Body prose: `prose-sm sm:prose-base`.
- Keep line length readable: container `max-w-2xl` (~65ch). Do not widen text columns beyond ~75ch.
- Use `truncate` for single-line overflow; `line-clamp-*` for multi-line.

## Spacing

- Section spacing: first section `mt-10`, following `mt-8`, footer `mt-12`.
- Hero/title block: `mt-10 sm:mt-12`.
- Use consistent scale (Tailwind spacing). Avoid arbitrary `mt-[13px]`.
- Vertical rhythm inside cards: `px-4 py-3`, `px-5 py-3`.

## Touch and interaction

- Minimum touch target: 44x44px (WCAG 2.5.5). Use `min-h-[44px] min-w-[44px]` or `h-9 w-9` (36px) only for dense desktop controls; prefer `h-10 w-10` on mobile.
- Buttons in this site use `h-7`/`h-9` with padding; keep clickable area adequate.
- Add `transition` and `hover:` states; also support `focus-visible:` outlines for keyboard users.
- Modals: `fixed inset-0` with centered panel; panel `max-h-[85vh]` and `overflow-y-auto`.
- Avoid `fixed`/floating controls except modal backdrop and back-to-top; keep them inside the column.

## Images and media

- Always set `width`/`height` or `aspect-ratio` to prevent layout shift (CLS).
- Use `object-cover`/`object-contain` with a fixed aspect container (`aspect-square`, `aspect-video`).
- Responsive images: `srcset` + `sizes` when multiple resolutions exist.
- Skeleton placeholders while loading (`animate-pulse`).
- Lazy-load below-the-fold images (`loading="lazy"`).

## Preventing horizontal scroll

- Never set widths larger than viewport without `max-w-full`.
- Use `min-w-0` on flex children.
- Use `overflow-x-auto` only for tables/code blocks, not page layout.
- Test at 320px width.

## Accessibility and semantics

- Use semantic landmarks: `header`, `main`, `footer`, `nav`, `article`, `section`.
- One `h1` per page; logical heading order.
- Provide `aria-label` for icon-only buttons.
- Respect `prefers-reduced-motion`: disable animations when requested.
- Ensure color contrast (zinc palette chosen for this).
- Skip link to main content when nav is long.

## Dark mode

- This site toggles `.dark` on `html`. Use `dark:` variants for every color.
- Test both themes at mobile and desktop widths.

## Decision checklist (before coding)

1. What is the primary content? Make it full width on mobile.
2. Is there more than one logical group side by side? If yes, use grid; otherwise stack.
3. Does the side-by-side layout still read at 640px? If not, keep stacked until `sm:`/`md:`.
4. Are touch targets at least 44px on mobile?
5. Does text stay within 45-75ch?
6. No horizontal scroll at 320px?
7. Both light and dark themes verified?

## Applying to this repo

- Reuse the exact class patterns from `ynwd-site-content` skill for shell, header, title block, sections, rows, footer, modal.
- Keep palette to zinc (plus backdrop and red-400 errors).
- No thick borders, filled card backgrounds, or extra shadows.
- New sections follow spacing `mt-10`/`mt-8` and typography scale above.
- When adding a new page template under `src/`, copy the shell from `src/post.html` or `src/index.html`.
- Run `npm run build` and check at mobile (375px) and desktop (1280px) widths.

## Anti-patterns

- `w-screen` causing horizontal scroll.
- Fixed pixel widths for containers.
- Desktop-first with `max-width` overrides.
- Hiding content with `hidden` instead of reflowing.
- Touch targets below 44px on mobile.
- Text columns wider than 75ch.
- Absolute positioning for layout.
- Different breakpoints per component without reason.
