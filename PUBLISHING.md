# Publishing Sprocket 0.5.0

The bundle is ready for a public GitHub repository but has not been published. The following instructions assume a new, empty repository called `lms-sprocket` and the GitHub CLI (`gh`) installed and authenticated. If the repository already exists, use its actual name and review its contents before pushing. No personal credentials are part of this bundle.

From the extracted `lms-sprocket-release` directory, run `gh auth status` and `git status` (if not yet a repository, that last command will report an error). Then initialize and publish:

```sh
# Run inside the extracted release directory.
# GitHub CLI authentication and git user identity must already be configured.
OWNER=$(gh api user --jq .login) &&
python3 build-release.py --github-repo "$OWNER/lms-sprocket" &&
git init -b main &&
git add Sprocket LICENSE README.md CHANGELOG.md TESTING.md PUBLISHING.md FORUM-ANNOUNCEMENT.md build-release.py repo.xml.in repo.xml .gitignore &&
git commit -m "Sprocket 0.5.0 community maintenance release" &&
gh repo create "$OWNER/lms-sprocket" --public --source=. --remote=origin --push &&
gh release create v0.5.0 dist/Sprocket-0.5.0.zip dist/SHA1SUMS dist/SHA256SUMS --repo "$OWNER/lms-sprocket" --target main --title "Sprocket 0.5.0" --notes-file CHANGELOG.md &&
printf 'LMS repository URL: https://raw.githubusercontent.com/%s/lms-sprocket/main/repo.xml\n' "$OWNER"
```

This publishes your source and release publicly under your GitHub account. Review all files first; the name and email associated with your Git commit may be public. The script calculates the LMS-required SHA-1 checksum from the actual built ZIP, and also supplies SHA-256 for independent verification. Never edit the ZIP after generating the checksums; if it changes, regenerate the repository metadata. For an existing release use a new version/tag rather than silently replacing binaries.

Verify the repository XML and download URL in a private browser window, then use a test LMS installation or a backed-up installation to test the published upgrade and cold restart before announcing. Remove any competing repository entry if it provides an incompatible Sprocket build. Submit the real raw `repo.xml` URL to the Lyrion community plugin repository after validation: https://github.com/LMS-Community/lms-plugin-repository .

Repository format reference: https://preview.lyrion.org/reference/repository-dev/ .
