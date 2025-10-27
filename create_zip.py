#!/usr/bin/env python
import os
import zipfile

# Set the name of the zip file
zip_filename = "scrollbar-fixer.zip"

# Get the absolute path of the source directory
source_dir = os.path.join(os.path.dirname(__file__), "../src")
assets_dir = os.path.join(os.path.dirname(__file__), "../assets")
LICENSE = os.path.join(os.path.dirname(__file__), "../LICENSE")
README = os.path.join(os.path.dirname(__file__), "../README.md")

# Resolve absolute path
source_dir = os.path.abspath(source_dir)
assets_dir = os.path.abspath(assets_dir)

# build dir
build_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../build"))
os.makedirs(build_dir, exist_ok=True)
zip_path = os.path.join(build_dir, zip_filename)

def copy_assets(zipf, files_dir, base_dir):
    for root, dirs, files in os.walk(files_dir):
        dirs[:] = [d for d in dirs if not d.startswith(".")]
        for file in files:
            if file.startswith("."):
                continue
            file_path = os.path.join(root, file)
            arcname = os.path.relpath(file_path, base_dir)
            zipf.write(file_path, arcname)

with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
    copy_assets(zipf, source_dir, source_dir)
    copy_assets(zipf, assets_dir, assets_dir)
    zipf.write(LICENSE, "LICENSE")
    zipf.write(README, "README.md")

print(f"{zip_filename} successfully created in {build_dir}!")
