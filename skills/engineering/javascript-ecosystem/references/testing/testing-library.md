---
type: Library Notes
title: "Testing Library (React + user-event)"
description: "From RTL 16, `@testing-library/dom` is a separate peer dependency you install explicitly, and RTL 16 supports React 19."
tags: [javascript, testing]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# Testing Library (React + user-event)

**Verified 2026-12-01.** Check the installed `@testing-library/react`, `@testing-library/user-event`, and `@testing-library/jest-dom` versions first; re-verify if newer than below.

**Current stable**: `@testing-library/react` 16.3, `@testing-library/user-event` 14.6, `@testing-library/jest-dom` 8.0 (Nov 2026). **LLM default bias**: RTL 12 to 13 with a bundled `@testing-library/dom`, user-event v13 (synchronous `userEvent.click()`), heavy `fireEvent` usage, manual `act()` wrapping, and jest-dom 5 or 6.

## The shift
From RTL 16, `@testing-library/dom` is a separate peer dependency you install explicitly, and RTL 16 supports React 19. user-event v14 made interactions async around `userEvent.setup()`. The guidance is to simulate real user interactions over dispatching raw events, and to use accessible queries. jest-dom followed suit: v7 also made `@testing-library/dom` a required peer and v8 dropped Vitest below 5.

## Stop / Start
| Stop (LLM default) | Start (current) |
| --- | --- |
| Synchronous `userEvent.click(el)` | `const user = userEvent.setup(); await user.click(el)` |
| Defaulting to `fireEvent` | `userEvent` for realistic interaction sequences |
| Manual `act()` wrapping | `findBy*` queries and `await waitFor(...)` |
| Relying on `@testing-library/dom` being bundled | Install it (and `@types/react-dom`) explicitly alongside RTL 16 and jest-dom 7+ |
| `container.querySelector` / `getByTestId` first | Accessible queries (`getByRole`, `getByLabelText`, `getByText`) |
| jest-dom 6 on any runner or Node | jest-dom 8 needs Node 22+ and, under Vitest, Vitest 5+ (stay on jest-dom 7 for Vitest 4) |

## Gotchas
- user-event is at 14.6.x; do not invent a v15. RTL is at v16, not v14, v15, or v17 as stale or speculative corpora may assume.
- Call `userEvent.setup()` before `render`, per test, not in `before`/`after` hooks. Direct `userEvent.click()` still works in v14 but is a migration aid.
- In Vitest Browser Mode, prefer the built-in `page` locators from `vitest/browser` over RTL plus jest-dom; RTL remains the JSDOM/happy-dom path.

## Companion
React paradigm notes in [../frameworks/react.md](../frameworks/react.md). The runner in [vitest.md](./vitest.md).

## Sources
- https://testing-library.com/docs/user-event/intro/
- https://github.com/testing-library/react-testing-library/releases
- https://github.com/testing-library/jest-dom/releases
