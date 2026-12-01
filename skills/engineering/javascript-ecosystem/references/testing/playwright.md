---
type: Library Notes
title: "Playwright"
description: "Playwright is the dominant modern end-to-end default, ahead of Cypress on satisfaction and adoption."
tags: [javascript, testing]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# Playwright

**Verified 2026-12-01.** Check the installed `@playwright/test` version first; re-verify if newer than below.

**Current stable**: 1.65 (Nov 2026). **LLM default bias**: 1.2x to 1.4x patterns, recommending Cypress as the e2e default, treating Playwright as a newer alternative rather than the incumbent, and the `@playwright/experimental-ct-*` component-testing packages.

## The shift
Playwright is the dominant modern end-to-end default, ahead of Cypress on satisfaction and adoption. It offers free parallelization and sharding, real multi-engine coverage (Chromium, Firefox, WebKit), and multi-tab and multi-context testing. Recent releases lean hard into agent-driven testing: the MCP server and `playwright-cli` ship in the package (1.62), Test Agents (planner, generator, healer), WebMCP (1.64), and AI-oriented aria snapshots. Component testing moved off the experimental packages to a stable stories-and-gallery model on the main runner (1.62).

## Stop / Start
| Stop (LLM default) | Start (current Playwright) |
| --- | --- |
| Defaulting to Cypress for new e2e suites | Defaulting to Playwright |
| `page.waitForTimeout` and manual sleeps | Auto-waiting web-first assertions (`await expect(locator).toBeVisible()`) |
| CSS or XPath selectors as the primary locator | Role, text, and label locators (`getByRole`, `getByText`, `getByLabel`) |
| Manual browser and context teardown | `await using` disposables (1.59+) for automatic cleanup |
| `@playwright/experimental-ct-react` / `-vue` with inline JSX `mount` | Stories (`*.story.*`) plus your own gallery page, mounted via the built-in `mount` fixture from `@playwright/test` |
| Stubbing `navigator.credentials` by hand for passkey flows | The `browserContext.credentials` virtual WebAuthn authenticator (1.61+) |
| `page.evaluate(() => localStorage.getItem(...))` | `page.localStorage` / `page.sessionStorage` (1.61+) |
| Driving the browser from an agent via ad-hoc scripts | `npx playwright cli` (token-efficient, skills via `playwright-cli install --skills`) or `npx playwright mcp` |

## Gotchas
- 1.65 dropped Node 20 (release notes), made sharded runs fail when no tests match (unless `--pass-with-no-tests`), and makes actions wait for elements to be not inert.
- The `experimental-ct-*` packages stopped receiving updates (1.63); Svelte ct was removed in 1.59. Migrate to stories, or use Vitest Browser Mode for unit-level component tests.
- Since 1.62 most operations and web-first assertions take a `signal` (`AbortSignal`); it does not disable the default timeout (pass `timeout: 0` for that). Screenshots and `toHaveScreenshot()` snapshots can be WebP via a `.webp` name.
- 1.60 removed `Locator.ariaRef()` and the `videosPath` / `videoSize` context options.
- Regenerate Test Agent definitions (`npx playwright init-agents --loop=claude`, or `vscode`, `codex`, `opencode`) after every Playwright upgrade.
- The bundled browser is Chrome for Testing builds.

## Companion
Playwright covers e2e; unit and component tests go to [Vitest](vitest.md). [Cypress](cypress.md) is the runner-up e2e choice and the incumbent Playwright usually replaces.

## Agent skills
First-party: `playwright-cli install --skills` (add `-g` for all projects) installs skills that teach coding agents the CLI commands.

## Sources
- https://playwright.dev/docs/release-notes
- https://playwright.dev/docs/test-components
- https://playwright.dev/docs/test-agents
- https://playwright.dev/docs/getting-started-cli
