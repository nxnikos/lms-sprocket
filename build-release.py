#!/usr/bin/env python3
"""Build deterministic LMS plugin ZIP and optionally generate hosted repo.xml."""
import argparse
import hashlib
from pathlib import Path
import re
import xml.etree.ElementTree as ET
import zipfile

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "Sprocket"
DIST = ROOT / "dist"
FILES = (
    "API.pm", "Cache.pm", "Plugin.pm", "ProtocolHandler.pm", "Settings.pm", "URL.pm",
    "Protocols/HTTPS.pm", "custom-convert.conf", "custom-types.conf", "strings.txt",
    "install.xml", "HTML/EN/plugins/Sprocket/html/images/icon.png",
    "HTML/EN/plugins/Sprocket/settings/basic.html", "LICENSE",
)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--github-repo", help="Public GitHub owner/repository; generates repo.xml for release tag vVERSION")
    args = parser.parse_args()
    if args.github_repo and not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9-]*/[A-Za-z0-9_.-]+", args.github_repo):
        parser.error("--github-repo must have the form owner/repository")
    manifest = ET.parse(SRC / "install.xml").getroot()
    version = manifest.findtext("version")
    minimum = manifest.findtext("targetApplication/minVersion")
    if not version or not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", version) or not minimum:
        raise SystemExit("Invalid version metadata")
    DIST.mkdir(exist_ok=True)
    archive = DIST / f"Sprocket-{version}.zip"
    with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for name in sorted(FILES):
            info = zipfile.ZipInfo(name, date_time=(2026, 12, 18, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            z.writestr(info, (SRC / name).read_bytes(), compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
    with zipfile.ZipFile(archive) as z:
        assert z.testzip() is None
        assert set(z.namelist()) == set(FILES)
        for name in FILES:
            assert z.read(name) == (SRC / name).read_bytes()
    payload = archive.read_bytes()
    sha1 = hashlib.sha1(payload).hexdigest()
    sha256 = hashlib.sha256(payload).hexdigest()
    (DIST / "SHA1SUMS").write_text(f"{sha1}  {archive.name}\n")
    (DIST / "SHA256SUMS").write_text(f"{sha256}  {archive.name}\n")
    if args.github_repo:
        project = f"https://github.com/{args.github_repo}"
        template = (ROOT / "repo.xml.in").read_text()
        for key, value in {"VERSION": version, "MIN_VERSION": minimum, "PROJECT_URL": project,
            "ZIP_URL": f"{project}/releases/download/v{version}/{archive.name}", "SHA1": sha1}.items():
            template = template.replace(f"@{key}@", value)
        ET.fromstring(template)
        (ROOT / "repo.xml").write_text(template)
        print("Generated repo.xml")
    print(f"{archive.name}: SHA-1 {sha1}; SHA-256 {sha256}")

if __name__ == "__main__":
    main()
