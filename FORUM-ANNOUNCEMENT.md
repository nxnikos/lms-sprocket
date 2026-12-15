# Draft forum announcement — publish after installation test

**Sprocket 0.5.0 — Pocket Casts integration restored for LMS 9.1.1**

I've been using Sprocket again and found that its legacy HTTPS redirect workaround was incompatible with the current LMS HTTPS constructor. I've prepared a small unofficial maintenance update based on Alex Harper's original Sprocket 0.4. The patch uses LMS's native HTTPS handler and guards undefined player modes. No new dependencies or Pocket Casts API changes.

On LMS 9.1.1 / piCorePlayer with Material Skin, I tested playback, seeking, variable playback speed, synchronized players, resuming from the Pocket Casts app, syncing progress back to it, and removal of completed episodes from New Releases and the app's Up Next queue. Other platforms and versions haven't been comprehensively tested.

Repository: [insert published repo.xml URL]
Source and release: [insert GitHub repository URL]

Many thanks to Alex Harper for creating Sprocket in the first place. His original copyright and license are retained. Feedback from other LMS users is welcome.
