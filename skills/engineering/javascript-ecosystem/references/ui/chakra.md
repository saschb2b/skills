---
type: Library Notes
title: "Chakra UI"
description: "v3 is a complete rewrite."
tags: [javascript, ui]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# Chakra UI

**Verified 2026-12-01.** Check the installed `@chakra-ui/react` version first; re-verify if newer than below.

**Current stable**: v3.38 (Nov 2026; v3.0 shipped Oct 2024). No v4 announced. **LLM default bias**: v2, and v1. The Emotion-based v2 API with `extendTheme`, framer-motion animations, and monolithic components.

## The shift
v3 is a complete rewrite. Styling moved off Emotion onto a Panda-style engine, component logic onto Ark UI (Zag.js state machines), and framer-motion is no longer a dependency. The component API changed pervasively, most visibly to a namespaced compound pattern, with a new theming system via `createSystem`.

## Stop / Start
| Stop (LLM default) | Start (Chakra v3) |
| --- | --- |
| `extendTheme({...})` + `<ChakraProvider theme={theme}>` | `createSystem(defaultConfig, {...})` + `<ChakraProvider value={system}>` |
| Monolithic `<Modal>` / `<Menu>` / `<Accordion>` | Compound parts (`Dialog.Root` + `Dialog.Trigger` + `Dialog.Content`, `Menu.Root`) |
| Assuming Emotion + framer-motion underneath | The Panda-style engine + Ark UI; framer-motion is gone |
| v2 prop names and theme shape | The v3 token and recipe system (run the official codemod) |
| `@chakra-ui/react@2` | `@chakra-ui/react@3` and the v3 snippets/CLI |

## Gotchas
- v3 is a hard break from v2. Nearly everything changed (deps, props, config schema, some token names). The official codemod (`npx @chakra-ui/codemod upgrade`, `--dry` to preview) automates most of the v2 to v3 migration.
- v3 supports RSC and Next.js out of the box, unlike the v2 Emotion runtime.
- Park UI (Ark UI + Panda CSS) is a sibling project whose patterns rhyme with v3. Do not conflate the two.
- The 3.x minors keep adding components (for example `Command` in 3.38) and changing some rendered elements for accessibility (`Popover.Title` now renders an `h2`). Check the installed minor before relying on a newer part.

## Companion
Chakra's peers among styled component libraries are [Mantine](mantine.md) and [Material UI](mui.md); its Ark UI base sits alongside the primitives in [headless UI](headless-ui.md).

## Agent skills
Chakra ships first-party agent resources: an MCP server (`@chakra-ui/react-mcp`, docs at chakra-ui.com/docs/get-started/ai/mcp-server), `llms.txt` files including a v3 migration file, and three skills (`chakra-ui-builder`, `chakra-ui-migrate`, `chakra-ui-refactor`) installed with `npx skills add https://github.com/chakra-ui/chakra-ui/tree/main/skills`. Prefer them over recalled v2 APIs.

## Sources
- https://www.chakra-ui.com/blog/00-announcing-v3
- https://chakra-ui.com/docs/get-started/migration
- https://chakra-ui.com/docs/get-started/ai/skills
- https://github.com/chakra-ui/chakra-ui/releases
