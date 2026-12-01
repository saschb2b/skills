---
type: Library Notes
title: "Material UI (MUI)"
description: "The major line jumped v5 to v6 to v7 to v9 (no v2, no v8) to share a major with MUI X."
tags: [javascript, ui]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# Material UI (MUI)

**Verified 2026-12-01.** Check the installed `@mui/material` version first; re-verify if newer than below.

**Current stable**: v9.6 (Nov 2026; v9.0 shipped Apr 2026). v10 is in alpha (`next` tag), not production. **LLM default bias**: v5, often v4. `makeStyles`/`withStyles`, the old `Grid` with `item`/`xs`/`md`, system props like `<Box mt={2}>`, and Emotion theming as the assumed default.

## The shift
The major line jumped v5 to v6 to v7 to v9 (no v2, no v8) to share a major with MUI X. The architectural moves across that span are CSS-variables theming (`cssVariables`), a rewritten `Grid` (Grid v2, now just `Grid`), and ongoing decoupling from Emotion. v9 itself is a cleanup major: the deprecated system props, `components`/`componentsProps`, `inputProps`, and `GridLegacy` are gone. The separately marketed Pigment CSS zero-runtime engine is paused, so it is not the production styling path.

## Stop / Start
| Stop (LLM default) | Start (current MUI) |
| --- | --- |
| `makeStyles` / `withStyles` / `createStyles` | `sx` for one-offs, `styled()` for reusable components |
| Assuming v5 or v6 is current | Target `@mui/material@^9`; pin MUI X to the matching v9 |
| `<Grid item xs={6} md={4}>` or `GridLegacy` | `<Grid size={{ xs: 6, md: 4 }}>` (no `item` prop; `GridLegacy` removed in v9) |
| System props on `Box`/`Stack`/`Typography` (`<Box mt={2} bgcolor="...">`) | Move them into `sx` (removed in v9; codemod `v9.0.0/system-props`) |
| `components` / `componentsProps`, `inputProps` / `inputRef` | `slots` / `slotProps` (`slotProps.input`, `slotProps.htmlInput` on `TextField`) |
| Reaching for Pigment CSS as the new default | Stay on the Emotion-backed `styled`/`sx` runtime; Pigment is paused |
| Separate light and dark themes, or `extendTheme` + `CssVarsProvider` | `createTheme({ cssVariables: true, colorSchemes: { light: true, dark: true } })` + `ThemeProvider` (`CssVarsProvider` is deprecated) |

## Gotchas
- There is no v2 and no v8. The sequence is v5, v6, v7, v9. Do not invent the missing numbers.
- MUI Core and MUI X share a major. v9 pairs with MUI X v9; mismatched majors are an anti-pattern.
- A v7 to v9 jump needs the official codemods (`npx @mui/codemod@latest v9.0.0/system-props <path>` plus the `deprecations/*` set).
- v9 raised the default browser targets (for example Chrome 117, Safari 17.0) and dropped `direction="column"` on `Grid`; use `Stack` for vertical layout.
- v10 exists only as an alpha. Do not target it for production.
- Base UI is MUI's actively developed headless layer.

## Companion
Color-role usage (the 10 roles, `alpha()`, the audit) is inlined in [theme-colors.md](./theme-colors.md). The standalone **theme-colors** skill is an optional deeper dive. This file is versions and paradigms only.

## Sources
- https://mui.com/versions/
- https://mui.com/blog/introducing-mui-v9/
- https://mui.com/material-ui/migration/upgrade-to-v9/
- https://github.com/mui/material-ui/blob/master/CHANGELOG.md
