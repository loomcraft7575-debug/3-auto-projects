# DESIGN.md — Simple Work Tools Studio

## Visual Direction: "Paper & Instruments" (Swiss Editorial Utility Studio)

Inspired by Swiss international print grids, Stripe Press, Linear documentation, and physical drafting instruments. Designed to eliminate every generic LLM visual tell ("AI slop") in favor of human editorial authority, immediate utility, and tactile clarity.

### 1. Hard Bans (Zero Tolerance)
- **Zero Emojis:** Never use Unicode emojis (`⚡`, `🚀`, `🤖`, `🔥`, `🎁`, `🛡️`, `📈`, `⚠️`) anywhere in headings, navigation, buttons, tags, favicons, tables, or PDF reports. Use crisp `1.5px`-stroke inline SVGs only where an icon genuinely aids scanning.
- **Zero Dark-Navy / Neon-Purple-Cyan Slop:** No `#070b14` / `#0f172a` backgrounds, no purple-to-blue gradients, no gradient text (`background-clip: text`), and no glowing colored drop-shadows.
- **Zero One-Sided Colored Card Bars:** Never apply `border-top: 4px solid`, `border-left: 4px solid`, or `border-right: 4px solid` on rounded boxes.
- **Zero Eyebrow / Kicker Pills Above Headings:** Do not stack pill badges above `h1` or `h2` elements. Let typographic scale and hierarchy speak directly.
- **Zero Nested Cards-in-Cards or Equal 3-Card Bento Grids:** Structure content with horizontal hairline rules (`1px solid`), asymmetric editorial splits, specification tables, and recessed instrument wells.

### 2. Color Tokens (High-Contrast Warm Paper & Carbon Ink)
- `--paper`: `#F7F6F2` (Primary page ground — neutral warm paper, low glare)
- `--sheet`: `#FFFFFF` (Interactive work surface / active instrument panel)
- `--recess`: `#EFECE6` (Recessed input tracks, code wells, and segmented controls)
- `--ink`: `#141413` (Primary headings, masthead rules, and primary button fill — 16.8:1 contrast)
- `--text`: `#262522` (Body copy — 13.4:1 contrast)
- `--muted`: `#57554F` (Secondary captions and metadata — ≥6.5:1 contrast, never low-contrast gray)
- `--rule`: `rgba(20, 20, 19, 0.12)` (Hairline structural dividers)
- `--rule-strong`: `#141413` (1px editorial masthead & section rules)
- `--patina`: `#0F5C4D` (Verified states, passed checks, positive ATS matches — ≥7.1:1 contrast)
- `--patina-bg`: `#E6F2EF` (Subtle surface tint for matched tokens)
- `--vermilion`: `#B4341D` (Missing ATS terms, critical warnings, price savings accent — ≥5.8:1 contrast)
- `--vermilion-bg`: `#FCECE8` (Subtle surface tint for missing tokens)

### 3. Typography & Mathematical Scale (Anchored at `16px`)
- **Arabic Display & Body:** `'IBM Plex Sans Arabic', sans-serif` (weights 400, 500, 600, 700)
- **Latin Editorial Display:** `'Newsreader', Georgia, serif` (weight 500–600, tight tracking `-0.025em`)
- **Latin Functional UI:** `'IBM Plex Sans', -apple-system, sans-serif` (weights 400, 500, 600, 700)
- **Machine / Code / Counts:** `'JetBrains Mono', ui-monospace, monospace` (strictly reserved for code, file paths, prices, and tabular metrics with `font-variant-numeric: tabular-nums`)
- **Scale:** `12px` (`0.75rem`), `14px` (`0.875rem`), `16px` (`1rem` base body, `1.6` line-height, `68ch` max measure), `20px` (`1.25rem`), `28px` (`1.75rem`), `40px` (`2.5rem`, `1.12` line-height, `text-wrap: balance`).

### 4. Print & PDF Editorial Rules (`@page`)
- Physical units (`mm` and `pt`) on `A4` (`margin: 18mm 20mm 22mm 20mm`).
- Masthead hairline rule (`0.75pt solid #141413`), clean borderless specification tables with `0.5pt solid #D4D1C9` row dividers, strict orphan/widow and `break-inside: avoid` pagination control so no page ever has awkward blank voids.
