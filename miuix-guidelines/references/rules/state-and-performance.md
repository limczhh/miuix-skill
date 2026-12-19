# State, Data, and Performance Rules

Mandatory for stateful UI, persistence, async work, lists/icons, feedback, motion, permissions, and import/export.

Contents: [ownership](#state-ownership-and-lifecycle) · [persistence](#persistence-and-external-consumers) · [async](#async-work-and-entry-cost) · [lists & icons](#lists-and-image-loading) · [feedback & errors](#loading-errors-and-feedback) · [motion](#motion-and-high-frequency-state) · [external & permissions](#external-actions-and-permissions) · [import/export](#import-export-and-diagnostics) · [validation](#validation)

## State Ownership and Lifecycle

- Keep business/persisted state in screen/model/repository owners; keep transient popup/expanded UI state near renderers.
- Use `rememberSaveable` only for restorable drafts/presentation, never config storage.
- Give async jobs, listeners, and collectors explicit scopes (`collectAsStateWithLifecycle()` on Android).
- Remembered callbacks must see current state/strings via proper keys or `rememberUpdatedState`.
- Publish coherent snapshots; never mutate collections inside `@Immutable` holders or trigger side effects in recomposition.
- Restrict `CompositionLocal` to genuine tree-scoped context (backdrop/theme/coordinator); keep ordinary data explicit.
- When classic/Glass renderers coexist, resolve capability once above branches and share **1** route/pager/draft owner.

## Persistence and External Consumers

- Share 1 typed config contract & adapter across UI, storage, migration/import, and runtime consumers.
- Normalize invalid/non-finite numbers consistently; keep persisted keys independent of UI titles or index order.
- Distinguish local save from external/service application; report missing consumer, failure, or required restart.

## Async Work and Entry Cost

- Keep navigation chrome and skeletons immediately composable — **never** decode icons, scan packages, or hit disk/DB in composition.
- Avoid fake fixed `delay()` screens; stage UI readiness cleanly.
- Deduplicate snapshots across precomposed pager tabs; guard async results with request tokens so stale `finally` blocks never clear newer flags.
- Rethrow `CancellationException`; retain valid prior content or drafts on failure.

## Lists and Image Loading

- Dynamic lazy lists **MUST** use stable unique entity keys (never index or translated text) and `contentType` when row layouts vary.
- Cache heavy filter/sort/transform steps outside `LazyListScope`, keyed on real inputs (query, filter, sort, locale).
- Hoist selection/expanded/reorder state out of items that leave composition; keep each tab's scroll state separate.
- Decode icons off the composition thread at target px size with a bounded cache and fixed-size placeholders.

## Loading, Errors, and Feedback

- Model initial load (`InfiniteProgressIndicator`), pull-refresh (keep content), empty, unavailable capability, and failure/retry separately.
- Use **Miuix Snackbar** (unobstructed by nav bars, IME, or popups) for transient feedback — **DO NOT** use `Toast` (Skill 选择).
- Resolve Snackbar text/actions outside unkeyed remembered blocks; prevent tap-flooding duplicate messages.

## Motion and High-Frequency State

- Prefer stock component motion; animate owning layer (`transform`/alpha in draw/`graphicsLayer`) rather than invalidating composition.
- Use `derivedStateOf` only for coarse thresholds (`scroll > 0`), not continuous floats.
- Bind infinite coroutines/animations to active visibility (offscreen pager pages do not auto-cancel effects).
- Performance claims require real runtime measurements.

## External Actions and Permissions

- Route external links/settings through a shared launcher adapter handling missing handlers/denials (with Snackbar fallback).
- Keep permission request, system authorization, feature preference, and observed service state distinct; re-verify before execution.
- Keep Intent/package-manager code out of pure UI controls.

## Import, Export, and Diagnostics

- Cancelled document pickers are cancellations, not errors. Perform file IO off UI thread and close streams.
- Validate config version/types/invariants on import; exclude credentials/local-only keys from generic backups.

## Validation

Test initial load/refresh/error/retry, cancellation/token guards, tab reentry, icon cache invalidation, locale switches, config round-trip, and external-intent failure separately from source checks.
