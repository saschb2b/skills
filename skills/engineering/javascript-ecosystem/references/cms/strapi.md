---
type: Library Notes
title: "Strapi"
description: "Strapi 5 replaces the Entity Service API with the Document Service API: content is modeled as documents identified by a string `documentId`, and Draft & Publish treats draft and published as..."
tags: [javascript, cms]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# Strapi

**Verified 2026-12-01.** Check the installed `@strapi/strapi` version first; re-verify if newer than below.

**Current stable**: 5.x (5.64); 5.0 shipped Sep 2024. **LLM default bias**: Strapi v4. The Entity Service API (`strapi.entityService.*`), the nested `data.attributes` REST wrapper, numeric `id` as the only identifier, and draft/publish as a boolean.

## The shift
Strapi 5 replaces the Entity Service API with the Document Service API: content is modeled as documents identified by a string `documentId`, and Draft & Publish treats draft and published as distinct document versions. The REST and GraphQL response shape is flattened so attributes are no longer wrapped in `data.attributes`. Strapi 5 is TypeScript-first with an automated upgrade tool.

## Stop / Start
| Stop (Strapi v4) | Start (Strapi 5) |
| --- | --- |
| `strapi.entityService.findMany('api::x.x', ...)` | `strapi.documents('api::x.x').findMany(...)` |
| Keying records by numeric `id` in API calls | The string `documentId` |
| `response.data.attributes.title` | `response.data.title` (flattened, no `attributes` wrapper) |
| Draft/publish as a boolean flag | The version-based Draft & Publish model (the `status` param) |
| Core-service overrides written against Entity Service | Core services that delegate to the Document Service |
| The old GraphQL schema shape | The updated v5 GraphQL API (flattened, documentId-aware) |

## Gotchas
- Run the official upgrade tool, which applies codemods: `npx @strapi/upgrade minor` first (a major upgrade is refused unless you are on the latest v4 minor and patch), then `npx @strapi/upgrade major`. v4 to v5 is a real migration.
- Use the `Strapi-Response-Format: v4` request header as a temporary shim to migrate REST consumers endpoint-by-endpoint.
- REST still exposes a legacy `id` alongside `documentId`, but standardize new code on `documentId`.
- The Entity Service API is deprecated in Strapi 5, not removed, so old calls may still run; do not write new code against it.
- Strapi v4 reached end of life on April 30, 2026; 4.26.2 (June 2026) was the final v4 release. Old docs live at docs-v4.strapi.io.

## Companion
Code-first alternatives: [payload.md](./payload.md) runs inside a Next.js app, and [sanity.md](./sanity.md) keeps content in a hosted Content Lake queried with GROQ.

## Sources
- https://docs.strapi.io/cms/migration/v4-to-v5/introduction-and-faq
- https://docs.strapi.io/cms/api/document-service
- https://docs.strapi.io/cms/upgrade-tool
