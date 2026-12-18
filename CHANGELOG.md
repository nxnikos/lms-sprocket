# Changelog

## 0.5.1 — 2026-12-18

- Return an empty metadata hash instead of an undefined value when episode metadata is not yet available, avoiding LMS status-query exceptions.
- Handle metadata queries without a player object.
- Notify clients of new metadata only after successful retrieval.
- No changes to playback, seeking, HTTPS handling or Pocket Casts synchronization.

## 0.5.0 — 2026-12-15

Unofficial community maintenance release based on 0.4.

- Fixed HTTPS playback on tested LMS 9.1.1 by using the native LMS HTTPS handler directly. The old wrapper is retained in the source for provenance but is no longer invoked by the main protocol handler.
- Fixed undefined player-mode comparisons; players without a button-interface mode do not enter the special trick-play mode.
- Updated manifest version and set conservative minimum LMS version to 9.1.1.
- Added distribution documentation and original license file. No other functional changes.
