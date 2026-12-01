---
type: Library Notes
title: "Mantine"
description: "The Emotion removal already happened in v7 (native CSS modules plus CSS variables, `createStyles` dropped); that is the shift most LLMs miss."
tags: [javascript, ui]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# Mantine

**Verified 2026-12-01.** Check the installed `@mantine/core` version first; re-verify if newer than below.

**Current stable**: v9.8 (Nov 2026; v9.0 shipped Mar 2026), React 19.2+ only (`react@^19.2.0` peer). **LLM default bias**: v6 and earlier, frequently the pre-v7 Emotion era with `createStyles`.

## The shift
The Emotion removal already happened in v7 (native CSS modules plus CSS variables, `createStyles` dropped); that is the shift most LLMs miss. v9 then pushes the baseline to React 19.2+ (uses `useEffectEvent`, `Activity`), changes several defaults, and renames some props. The 9.x minors are additive (new packages such as `@mantine/lightbox` and `@mantine/emoji`, many new components) with no further breaking renames.

## Stop / Start
| Stop (LLM default) | Start (current Mantine) |
| --- | --- |
| `createStyles` / Emotion styling (v6 and earlier) | CSS modules plus the `classNames`/`styles` props and Mantine CSS variables |
| Assuming v6 or v7 is current | `@mantine/*@^9`, which requires React 19.2+ |
| `<Grid gutter={...}>` | `<Grid gap={...}>` (renamed in v9) |
| `<Collapse in={...}>` | `<Collapse expanded={...}>` (renamed in v9) |
| `useCallback`/`useMemo` around hook callbacks | Pass them directly (v9 hooks use `useEffectEvent`) |

## Gotchas
- v9 is React 19.2+ only. If stuck on React 18, stay on 8.3.x, but note it has had no release since Mar 2026 (8.3.18); plan the React upgrade.
- Peer-dependency bumps in v9: Tiptap 3+ (`@mantine/tiptap`), Recharts 3+ (`@mantine/charts`).
- The Emotion removal is a v7 change, not v9. Plenty of stale guidance still references `createStyles`.
- Check the installed minor before writing against a component: many (`Tour`, `PhoneInput`, `Mentions`, `Cascader`, `EmojiPicker`) only exist in late 9.x.

## Companion
Mantine's peers among styled component libraries are [Chakra UI](chakra.md) and [Material UI](mui.md).

## Agent skills
Mantine ships first-party agent resources: `https://mantine.dev/llms.txt` (and `llms-full.txt`), an MCP server (`claude mcp add mantine -- npx -y @mantine/mcp-server`) that searches the current docs, and skills (`mantine-form`, `mantine-combobox`, `mantine-custom-components`) installed with `npx skills add https://github.com/mantinedev/skills --skill <name>`. Prefer them over recalled v6 or v7 APIs.

## Sources
- https://mantine.dev/changelog/9-0-0/
- https://mantine.dev/changelog/7-0-0/
- https://mantine.dev/changelog/9-8-0/
- https://mantine.dev/guides/llms/
