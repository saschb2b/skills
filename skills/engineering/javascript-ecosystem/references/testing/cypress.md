---
type: Library Notes
title: "Cypress"
description: "Cypress is still actively developed (v16 adds native browser networking with HTTP/2, faster typing and visibility checks, `cy.getByRole`, and agent tooling), but its position shifted to runner-up behind Playwright for new e2e projects."
tags: [javascript, testing]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# Cypress

**Verified 2026-12-01.** Check the installed `cypress` version first; re-verify if newer than below.

**Current stable**: 16.5 (Dec 2026); v16.0 GA Sep 2026. **LLM default bias**: Cypress 10 to 13, positioned as the leading or default e2e tool, with Cypress Cloud assumed necessary for parallelization, plus `Cypress.env()`, `cy.exec()`, and `cy.end()`.

## The shift
Cypress is still actively developed (v16 adds native browser networking with HTTP/2 in Chromium-family browsers, faster typing and visibility checks, browser memory management on by default, `cy.getByRole`, and agent tooling such as `cypress tap` and Cypress AI Skills), but its position shifted to runner-up behind Playwright for new e2e projects. Its differentiators are time-travel debugging and the in-browser architecture. Its constraints are experimental-only WebKit, JS and TS only, and paid Cloud for first-class parallelization.

## Stop / Start
| Stop (LLM default) | Start (current) |
| --- | --- |
| Positioning Cypress as the default e2e choice | Playwright as the default; Cypress as a deliberate pick for its time-travel DX |
| Assuming Cypress tests Safari or WebKit | Chrome, Edge, and Firefox families; WebKit only behind `experimentalWebKitSupport`. Use Playwright for real WebKit coverage |
| Relying on free built-in parallelization | Cypress Cloud (paid) versus Playwright's free sharding |
| `Cypress.env('KEY')` and `env` in test config overrides | `cy.env()` for secrets, `Cypress.expose()` / `expose` for public values (`Cypress.env()` removed in v16) |
| `cy.exec('...')` and `execTimeout` | `cy.task()` and `taskTimeout` (`cy.exec()` removed in v16) |
| `cy.end()` to terminate a chain | Delete it; the next `cy.<command>()` starts a new chain (removed in v16) |
| `experimentalFastVisibility`, `experimentalMemoryManagement` | Defaults now: `visibilityStrategy: 'modern'`, `manageBrowserMemory: true` |
| `cy.findByRole()` via the Cypress Testing Library plugin | Built-in `cy.getByRole(role, { name })` (16.2+) |
| Electron as the default run browser, Node 20 | Set `defaultBrowser` (Electron is deprecated as a test browser); Node 22, 24, or 26+ |

## Gotchas
- v16 component testing requires Angular 21+, Vite 8 (for `@cypress/vite-dev-server`), and Next.js 15.0.4+ or 16.
- `cy.getCookie()`/`getCookies()`/`getAllCookies()` and `cy.getAllLocalStorage()`/`getAllSessionStorage()` are queries now: overwrite them with `Cypress.Commands.overwriteQuery()`.
- Default `keystrokeDelay` dropped from 10 to 0, and `Cypress.config()` can no longer set `viewportWidth`, `viewportHeight`, or `blockHosts` mid-test (it throws).
- Chromium-family browsers now use native network interception; `forceHttp1` is a deprecated temporary escape hatch.
- `cy.getByRole` matches native elements by default and yields every match instead of failing on multiples; chain `.filter()` for states like `checked`.
- TypeScript 7 is supported for spec and support file preprocessing and in the component testing setup wizard (working since 15.19).

## Companion
[Playwright](playwright.md) is the default for new e2e suites and the usual migration target from Cypress; Cypress is the runner-up covered here.

## Agent skills
First-party Cypress AI Skills live in the open-source `cypress-io/ai-toolkit` (`npx skills add cypress-io/ai-toolkit`): `cypress-author`, `cypress-explain`, `cypress-tap` (live `cypress open` session, 15.21+), `cypress-cloud-cli`, and `cypress-docs`. Free, no Cypress Cloud account needed (except `cypress-cloud-cli`).

## Sources
- https://docs.cypress.io/app/references/changelog
- https://docs.cypress.io/app/references/migration-guide
- https://docs.cypress.io/app/references/launching-browsers
- https://docs.cypress.io/api/commands/getbyrole
- https://docs.cypress.io/app/tooling/ai-skills
