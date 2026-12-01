---
type: Library Notes
title: "Motion (formerly Framer Motion)"
description: "The library was rebranded from `framer-motion` to `motion` and is now an independent, framework-agnostic project spanning vanilla JavaScript, React (`motion/react`), and Vue (`motion-v`)."
tags: [javascript, ui]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# Motion (formerly Framer Motion)

**Verified 2026-12-01.** Check whether the project depends on `motion` or the old `framer-motion`; re-verify if newer than below.

**Current stable**: 14.x (14.14, Nov 2026), published as the `motion` package (v13 Aug 2026, v14 Oct 2026). **LLM default bias**: `framer-motion` with `import { motion } from "framer-motion"`, the React-only framing, and assuming 11.x or 12.x is the latest major.

## The shift
The library was rebranded from `framer-motion` to `motion` and is now an independent, framework-agnostic project spanning vanilla JavaScript, React (`motion/react`), and Vue (`motion-v`). The React API itself did not break in the v12 rename; only the package name and import path changed. The majors since are small: v13 dropped the optional `@emotion/is-prop-valid` dependency, and v14 has no breaking React changes (it pins the internal `framer-motion`, `motion-dom`, `motion-utils` versions).

## Stop / Start
| Stop (LLM default) | Start (current Motion) |
| --- | --- |
| `npm install framer-motion` | `npm install motion` |
| `import { motion } from "framer-motion"` | `import { motion } from "motion/react"` |
| `import { useScroll, AnimatePresence } from "framer-motion"` | Import those from `"motion/react"` |
| Treating it as React-only | Framework-agnostic (`motion` vanilla, `motion/react`, `motion-v` for Vue) |
| Referencing `framer-motion` as the current package | `motion` is canonical; `framer-motion` is the legacy name |
| `motion(StyledDiv)` / relying on auto prop filtering with styled-components or Emotion | `motion.create(StyledDiv)`, or pass `isPropValid` to `<MotionConfig isValidProp={...}>` (v13+) |

## Gotchas
- Migration is mechanical: uninstall `framer-motion`, install `motion`, swap `"framer-motion"` to `"motion/react"`. No breaking React API changes in the rename.
- Vue uses the separate `motion-v` package, not `motion/react`. Do not conflate the import paths.
- In the Next.js App Router, motion components still need `"use client"`.
- v13 removed the optional `@emotion/is-prop-valid` dependency. If a styled `motion` component starts forwarding unknown props to the DOM, inject the filter explicitly (`MotionConfig isValidProp`) or use the styling library's own `shouldForwardProp` / transient props.
- `framer-motion` still publishes in lockstep (same version numbers) as an internal dependency of `motion`. Do not mix the two names in one app.

## Companion
Motion animates [React](../frameworks/react.md) components through `motion/react`; its React-free core also works with other frameworks.

## Agent skills
Motion ships an official AI Kit: a `/motion` skill plus hosted MCP servers, installed with `npx motion-ai`. Docs search and best practices are free; some tools (spring generation, audits, premium examples) need a Motion+ account.

## Sources
- https://motion.dev/docs/react-installation
- https://motion.dev/docs/react-upgrade-guide
- https://github.com/motiondivision/motion/blob/main/CHANGELOG.md
- https://motion.dev/docs/ai-kit
