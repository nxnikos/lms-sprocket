# Sprocket for Lyrion Music Server

**0.5.1 — unofficial community maintenance release (2026-12-18)**

Sprocket integrates Pocket Casts with Lyrion Music Server (formerly Logitech Media Server), allowing podcast playback on LMS players with listening progress synchronized to Pocket Casts. Originally written by Alex Harper (2019). This release is based on his version 0.4 and preserves the original license and plugin identity. It is not an official Pocket Casts, Lyrion, or original-author release.

## What changed

- Prevent LMS status-query exceptions when episode metadata is missing or expired.

- Use LMS's native HTTPS protocol handler instead of the legacy Sprocket wrapper, which can re-enter the constructor when modern LMS invokes `open`.
- Guard the two trick-play mode comparisons against undefined player modes.
- Preserve the existing features, private API implementation, settings, and audio pipeline. No new dependencies.

## Compatibility

Tested on LMS 9.1.1 running on piCorePlayer / Raspberry Pi 4, with Material Skin and synchronized players. Older LMS versions are not claimed compatible; the package and repository advertise 9.1.1 as the conservative minimum. Other OSes and later LMS versions have not been independently tested. Existing SoX support is required for the original MP3 tempo pipeline. Pocket Casts uses a private API that may change without notice.

## Installation

After the repository has been published, add its raw `repo.xml` URL under LMS Settings > Manage Plugins (additional repositories), apply, and install or update Sprocket. Restart LMS if requested. Configure Pocket Casts in the Sprocket settings if required. The plugin identifier and preference namespace are unchanged; back up existing preferences and plugin files before updating. Avoid installing duplicate copies in different plugin directories.

For a manual installation, stop LMS and extract the contents of the versioned plugin ZIP into a single `Sprocket` directory in an LMS plugin search path. Do not mix it with another installed copy. Restart LMS and verify the version. On piCorePlayer, use a persistent plugin directory. The precise path depends on the installation.

To roll back, stop LMS, restore the original plugin directory from backup, and restart. Remove the added repository if it would otherwise offer the update again.

## Features

Subscriptions, New Releases, In Progress, Starred, Up Next, episode playback, bidirectional listening position, seeking, variable playback speed, and integration with synchronized LMS players. Playback speed is configured in the existing Sprocket settings.

See [TESTING.md](TESTING.md) for what was actually tested and [CHANGELOG.md](CHANGELOG.md) for the release notes.

## Build and publish

See [PUBLISHING.md](PUBLISHING.md). The prebuilt ZIP is in `dist/`. `repo.xml.in` is a template, not an installable repository; use the build script with your real public GitHub repository to generate `repo.xml`.

## License

See [LICENSE](LICENSE). Original copyright and license notices are preserved. Pocket Casts and Lyrion are names of their respective projects; no endorsement is implied.
