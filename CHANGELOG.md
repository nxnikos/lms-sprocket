# Changelog

## 0.5.0 — 2026-12-15

Unofficial community maintenance release based on 0.4.

- Fixed HTTPS playback on tested LMS 9.1.1 by using the native LMS HTTPS handler directly. The old wrapper is retained in the source for provenance but is no longer invoked by the main protocol handler.
- Fixed undefined player-mode comparisons; players without a button-interface mode do not enter the special trick-play mode.
- Updated manifest version and set conservative minimum LMS version to 9.1.1.
- Added distribution documentation and original license file. No other functional changes.
