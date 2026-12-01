---
type: Library Notes
title: "React Native (with Expo)"
description: "The New Architecture (Fabric renderer, TurboModules, JSI) is the only architecture since React Native 0.82, and new apps start from a framework (Expo)."
tags: [javascript, mobile]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# React Native (with Expo)

**Verified 2026-12-01.** Check the installed `react-native` and Expo SDK versions first; re-verify if newer than below.

**Current stable**: React Native 0.88 (Oct 2026; React 19.3, Hermes V1); Expo SDK 58 (Oct 2026, bundles React Native 0.88). New Architecture only since 0.82. **LLM default bias**: `npx react-native init`, the old bridge architecture, `newArchEnabled` toggles, bare React Native as the default path, class components, and deep imports from `react-native/Libraries/*`.

## The shift
The New Architecture (Fabric renderer, TurboModules, JSI) became the default in 0.76 and the only architecture in 0.82; the legacy flags are ignored. Hermes V1 and precompiled iOS binaries are the default since 0.84, the Strict TypeScript API is the default since 0.87, and 0.88 dispatches events through the W3C `EventTarget` model. The official docs recommend building new apps with a framework, featuring Expo, with Expo Router for file-based routing. React Native now lives under the React Foundation (repos moved from `facebook/` to `react/` in 2026).

## Stop / Start
| Stop (LLM default) | Start (current) |
| --- | --- |
| `npx react-native init MyApp` | `npx create-expo-app@latest` (or `npx @react-native-community/cli@latest init MyApp` for bare) |
| Bare React Native as the default path | A framework first (Expo), per the official Get Started |
| `newArchEnabled=false` / `RCT_NEW_ARCH_ENABLED=0` to keep the bridge | Nothing to toggle: New Architecture only since 0.82 (flags ignored); stay on 0.81 / Expo SDK 54 if a dependency truly needs legacy |
| `import ... from 'react-native/Libraries/...'` | Root `react-native` exports only (Strict TypeScript API, default 0.87+); `*Props` types, `HostInstance` instead of `NativeMethods` |
| `InteractionManager.runAfterInteractions` | `requestIdleCallback` (`InteractionManager` removed in 0.87) |
| Hand-rolled navigation | Expo Router (file-based, universal across iOS, Android, web) |
| Class components and legacy lifecycles | Function components and Hooks |

## Gotchas
- `react-native init` was deprecated at the end of 2024 and removed in 0.77; uninstall any global `react-native-cli`.
- The Strict TypeScript API opt-out (`customConditions: ["react-native", "react-native-legacy-deep-imports"]` in tsconfig) is temporary and goes away after 0.88. Migrate deep imports instead.
- 0.87 raised floors: Node.js 22.13+, Kotlin 2.0+, compileSdk 37. It also removed the `Modal` `animated` prop, several `StatusBar` props, and the root `Touchable` export.
- Apps built with the iOS 27 SDK (Xcode 27) need the UIScene lifecycle. React Native 0.88 supports `SceneDelegate`; Expo SDK 58 prebuild generates it, so custom `AppDelegate` code may need moving.
- Expo SDK 58 makes Expo Router server output the default and stabilizes data loaders, SSR, middleware, and native tabs; `withLayoutContext` is deprecated for `integrateWithRouter`. Android release builds enable R8 by default.
- Deprecated for removal: `react-native/Libraries/Core/InitializeCore` (use `react-native/setup-env`), `ImageBackground`, iOS `InputAccessoryView`.
- React Native 0.88 runs React 19.3, so the React 19 component-level corrections (function components, Hooks, `ref` as a prop) in [../frameworks/react.md](../frameworks/react.md) apply to React Native components too.
- Upgrade `react-native` through the Expo SDK (`npx expo install expo@^58.0.0 --fix`), not by bumping it on its own. Each SDK pins one React Native version, and an SDK can trail the bare React Native latest by a version.
- Expo is a production-grade framework now, not just a prototyping sandbox; the bare workflow remains for constrained cases.

## Companion
[../frameworks/react.md](../frameworks/react.md) covers the component model and hooks that React Native shares with the web.

## Agent skills
Expo publishes official agent skills (`npx skills add expo/skills`, or the Claude Code plugin `expo@claude-plugins-official`, which also registers the Expo MCP server), documented at docs.expo.dev/skills. Names are `expo-*` and `eas-*` (for example `expo-router`, `expo-native-ui`, `expo-upgrade`, `expo-data-fetching`, `eas-update`). The 0.87 release post points to a `migrate-to-strict-api` skill for the Strict TypeScript API migration. For Expo and React Native work, prefer the official skills.

## Sources
- https://reactnative.dev/docs/environment-setup
- https://reactnative.dev/docs/getting-started-without-a-framework
- https://reactnative.dev/blog/2025/10/08/react-native-0.82
- https://reactnative.dev/blog/2026/06/11/react-native-0.86
- https://reactnative.dev/blog/2026/08/11/react-native-0.87
- https://reactnative.dev/blog/2026/10/19/react-native-0.88
- https://expo.dev/changelog/sdk-58
- https://expo.dev/changelog/sdk-57
- https://docs.expo.dev/skills/
