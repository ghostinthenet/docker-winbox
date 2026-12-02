#!/usr/bin/env python3

import os
import subprocess
import tempfile
import urllib.request
import zipfile
from pathlib import Path

BASEURL = "https://download.mikrotik.com/routeros/winbox"
ARCHIVE = "WinBox_Linux.zip"

def image_exists(tag: str) -> bool:
    result = subprocess.run(
        ["docker", "image", "inspect", tag],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    return result.returncode == 0

def main() -> None:
    print(f"Checking for new image...")

    # Fetch current version
    with urllib.request.urlopen(f"{BASEURL}/LATEST.4") as resp:
        version = resp.read().decode("utf-8").strip()

    target_image = f"mikrotik/winbox:{version}"
    if image_exists(target_image):
        print(f"{target_image} image is already installed.")
        return

    url = f"{BASEURL}/{version}/{ARCHIVE}"

    # Set CT_USER and CT_PASSWORD environment variables if unset
    if "CT_USER" not in os.environ:
        os.environ["CT_USER"] = "admin"
    if "CT_PASSWD" not in os.environ:
        os.environ["CT_PASSWD"] = os.environ["CT_USER"]
    os.environ["CT_VERSION"] = version

    compose_dir = Path("compose")
    archive_path = Path(tempfile.gettempdir()) / ARCHIVE

    # Download WinBox
    urllib.request.urlretrieve(url, archive_path)

    # Extract the WinBox binary and preserve permissions
    with zipfile.ZipFile(archive_path, "r") as zf:
        info = zf.getinfo("WinBox")
        extracted_path = Path(zf.extract(info, path=compose_dir))
        unix_mode = info.external_attr >> 16
        if unix_mode:
            os.chmod(extracted_path, unix_mode)

    # Build and tag the Docker image
    subprocess.run(["docker", "compose", "build"], cwd=compose_dir, check=True)
    subprocess.run(
        ["docker", "tag", target_image, "mikrotik/winbox:latest"],
        cwd=compose_dir,
        check=True,
    )

if __name__ == "__main__":
    main()
