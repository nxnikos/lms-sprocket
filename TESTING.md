# Validation record

User-reported live validation of the patched 0.4 code on 2026-12-15, prior to packaging as 0.5.0. Environment: LMS 9.1.1, piCorePlayer, Raspberry Pi 4, Material Skin, synchronized LMS group.

| Test | Result |
|---|---|
| Authentication / podcast browsing with existing account | Passed |
| HTTP streaming (BBC) | Passed |
| HTTPS streaming (previously failing Megaphone episode) | Handler opened and playback mode entered in about 0.42 s; subsequent user confirmed grouped playback working |
| Resume from position saved by Pocket Casts | Passed |
| LMS playback position synchronized back to app | Passed |
| Seeking | Passed |
| Playback speed change | Passed |
| Grouped playback | Passed |
| Completed episode removed from New Releases | Passed |
| Completed episode removed from app Up Next queue | Passed |
| LMS stability during tests | Passed during observed session |
| Fresh login, fresh ZIP install and repository-based upgrade | Not tested |
| Full reboot persistence | Not tested; source stored on persistent SSD |
| Other LMS versions, platforms, podcast providers and formats | Not comprehensively tested |

Before announcing widely, perform an install or upgrade from the actual published ZIP and check a cold restart. No live LMS instance is available to the packager; runtime results above come from the user's live test session, not a separate automated test run. Archive integrity, manifest, and source identity are verified during packaging.

Unrelated UPnP search SQL and Groups status-query errors were observed in the LMS logs before the patch; this release does not attempt to fix them.

## 0.5.1 validation

The missing-metadata, cache-hit, missing-client and failed-request paths passed isolated mocked Perl tests. The patch was applied locally on LMS 9.1.1. The Captivate streaming cutout and UPnP search issue are outside this fix.
