# Design: Quotebook

The locked system. Every Hallmark run reads this first and pages share it. Change it on purpose; the file is the rule.

## System
- Genre: editorial
- Shape of the first page: Conversational FAQ
- Theme: Ink structure with Quotebook warm terracotta-orange app palette (deal 1/3, seed quote-discovery-library-visual-564a·fec40804·2026-12-10·r0) · draw: abef8d
- Axes: light/grotesk-sans/warm-orange · posture: restrained

## Tokens
`src/css/tokens.css` is the source of truth. The roles:
```css
:root {
  --color-paper: oklch(99% 0.005 75);  --color-paper-2: oklch(97% 0.009 75);  --color-paper-3: oklch(94% 0.013 72);
  --color-ink: oklch(20% 0.01 58);  --color-ink-2: oklch(34% 0.012 56);  --color-muted: oklch(48% 0.014 55);
  --color-rule: oklch(89% 0.01 70);  --color-rule-2: oklch(93.5% 0.007 72);
  --color-accent: oklch(52% 0.145 42);  --color-accent-ink: oklch(99% 0.005 75);
  --color-accent-soft: oklch(92% 0.045 60);  --color-accent-soft-ink: oklch(36% 0.105 40);
  --color-focus: oklch(52% 0.145 42);
  --font-display: "Epilogue", ui-sans-serif, system-ui, sans-serif;
  --font-body: var(--font-display);
  --font-outlier: "IBM Plex Mono", ui-monospace, monospace;
  --radius-card: 12px;  --radius-pill: 999px;  --rule-hair: 1px;
  --shadow-card: 0 20px 40px oklch(20% 0 0 / 0.16);
}
```
The spacing scale, the type scale, the easings and the durations live in `src/css/tokens.css`. Legacy custom properties (`--bg-color`, `--surface-color`, `--text-primary`, `--text-secondary`, `--primary-color`, `--border-color`, etc.) alias these tokens so shared app views (`quotes.html`, `poster.html`, `gallery/`, `blog/`) inherit the same Ink system without parallel hex definitions.

## Controls
- Primary: `--color-ink` fill with `--color-paper` ink · `10px` radius · `48px` height (`min-height: 48px`), one per page
- Secondary / Quiet: transparent or `--color-paper-2` with `1px solid var(--color-rule)` and `--color-ink` text · `10px` radius · same height
- State pills / tags: `--color-accent-soft` with `--color-accent-soft-ink` for active/in states; `1px` `--color-rule` outline for quiet metadata

## Motion
- Character: still (`Ink`) — nothing moves except direct state changes (`background-color`, `border-color`, `text-decoration-color`, `transform` on active press, or `<details>` disclosure expansion); no continuous marquees, no scroll-reveal opacity hiding, no bounce easing; under `prefers-reduced-motion: reduce`, transitions collapse to instant.

## Exports
`src/css/tokens.css` and `src/css/base.css` imported at the top of `src/css/style.css`.
