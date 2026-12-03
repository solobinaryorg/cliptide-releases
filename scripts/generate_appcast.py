#!/usr/bin/env python3
"""
generate_appcast.py
Adds or updates a release item in appcast.xml and syncs Casks/cliptide.rb.
Usage:
    python3 scripts/generate_appcast.py \
        --version 1.0.1 \
        --dmg-path /path/to/Cliptide-1.0.1.dmg \
        --minimum-system-version 26.0 \
        --notes "Fixed issue with..." \
        [--signature "<ed25519_sig>"] \
        [--appcast-path /path/to/appcast.xml] \
        [--download-base-url "https://downloads.example.com/cliptide/v{version}"]

By default the appcast is written to appcast.xml in this repository and the DMG link points to
the GitHub release. --appcast-path writes it elsewhere (the updates site), and --download-base-url
sets the folder that holds the DMG ({version} is replaced with the release version).
"""

import argparse
import datetime
import hashlib
import os
import re
import sys
import xml.etree.ElementTree as ET

def compute_sha256(filepath):
    hasher = hashlib.sha256()
    with open(filepath, 'rb') as f:
        while chunk := f.read(65536):
            hasher.update(chunk)
    return hasher.hexdigest()

def update_cask(cask_path, version, sha256_hash):
    if not os.path.exists(cask_path):
        print(f"Warning: Cask file {cask_path} does not exist.")
        return
    with open(cask_path, 'r', encoding='utf-8') as f:
        content = f.read()
    content = re.sub(r'version\s+"[^"]+"', f'version "{version}"', content)
    content = re.sub(r'sha256\s+("[^"]+"|:no_check)', f'sha256 "{sha256_hash}"', content)
    with open(cask_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Updated {cask_path} with version {version} and sha256 {sha256_hash}")

def update_appcast(appcast_path, version, dmg_url, length, notes, minimum_system_version, signature=None):
    ET.register_namespace('sparkle', 'http://www.andymatuschak.org/xml-namespaces/sparkle')
    ET.register_namespace('dc', 'http://purl.org/dc/elements/1.1/')
    
    if os.path.exists(appcast_path):
        tree = ET.parse(appcast_path)
        root = tree.getroot()
    else:
        root = ET.Element('rss', {
            'version': '2.0',
            'xmlns:sparkle': 'http://www.andymatuschak.org/xml-namespaces/sparkle',
            'xmlns:dc': 'http://purl.org/dc/elements/1.1/'
        })
        channel = ET.SubElement(root, 'channel')
        ET.SubElement(channel, 'title').text = 'Cliptide Updates'
        ET.SubElement(channel, 'link').text = 'https://solobinary.com/apps/cliptide'
        ET.SubElement(channel, 'description').text = 'Latest releases for Cliptide.'
        ET.SubElement(channel, 'language').text = 'en'
        tree = ET.ElementTree(root)

    channel = root.find('channel')
    if channel is None:
        channel = ET.SubElement(root, 'channel')

    # Remove any existing item for this version
    sparkle_ns = '{http://www.andymatuschak.org/xml-namespaces/sparkle}'
    for item in list(channel.findall('item')):
        ver_elem = item.find(f'{sparkle_ns}version')
        if ver_elem is not None and ver_elem.text == version:
            channel.remove(item)

    # Format pubDate RFC 822
    pub_date = datetime.datetime.now(datetime.timezone.utc).strftime('%a, %d %b %Y %H:%M:%S +0000')

    # Create new item
    item = ET.Element('item')
    ET.SubElement(item, 'title').text = f'Cliptide {version}'
    ET.SubElement(item, 'pubDate').text = pub_date
    # Sparkle compares sparkle:version with the installed app's CFBundleVersion.
    # Cliptide sets CFBundleVersion to the marketing version, so both are the same value.
    ET.SubElement(item, f'{sparkle_ns}version').text = version
    ET.SubElement(item, f'{sparkle_ns}shortVersionString').text = version
    ET.SubElement(item, f'{sparkle_ns}minimumSystemVersion').text = minimum_system_version
    
    desc_elem = ET.SubElement(item, 'description')
    desc_elem.text = f"<h2>Cliptide {version}</h2><p>{notes}</p>"

    enclosure_attribs = {
        'url': dmg_url,
        'length': str(length),
        'type': 'application/octet-stream'
    }
    if signature:
        enclosure_attribs[f'{sparkle_ns}edSignature'] = signature
    ET.SubElement(item, 'enclosure', enclosure_attribs)

    # Insert at top of items
    first_item_index = None
    for idx, child in enumerate(channel):
        if child.tag == 'item':
            first_item_index = idx
            break
    
    if first_item_index is not None:
        channel.insert(first_item_index, item)
    else:
        channel.append(item)

    # Indent XML (Python 3.9+)
    ET.indent(tree, space="  ", level=0)
    tree.write(appcast_path, encoding='utf-8', xml_declaration=True)
    print(f"Updated {appcast_path} with Cliptide {version}")

def main():
    parser = argparse.ArgumentParser(description="Update Cliptide appcast and cask.")
    parser.add_argument('--version', required=True, help="Release version (e.g. 1.0.1)")
    parser.add_argument('--dmg-path', required=True, help="Path to DMG file")
    parser.add_argument('--minimum-system-version', required=True, help="LSMinimumSystemVersion of the built app (e.g. 26.0)")
    parser.add_argument('--notes', default="General performance improvements and bug fixes.", help="Release notes HTML or text")
    parser.add_argument('--signature', default="", help="Sparkle EdDSA signature")
    parser.add_argument('--repo', default="solobinaryorg/cliptide-releases", help="GitHub repo (org/repo)")
    parser.add_argument('--appcast-path', default="", help="Where to write appcast.xml (default: appcast.xml in this repo)")
    parser.add_argument('--download-base-url', default="", help="Folder URL that holds the DMG; {version} is replaced")
    args = parser.parse_args()

    dmg_path = os.path.abspath(args.dmg_path)
    if not os.path.exists(dmg_path):
        print(f"Error: DMG file {dmg_path} does not exist.")
        sys.exit(1)

    file_size = os.path.getsize(dmg_path)
    sha256_hash = compute_sha256(dmg_path)
    print(f"DMG Size: {file_size} bytes")
    print(f"SHA256: {sha256_hash}")

    dmg_filename = os.path.basename(dmg_path)
    download_base = args.download_base_url.replace('{version}', args.version).rstrip('/') \
        or f"https://github.com/{args.repo}/releases/download/v{args.version}"
    dmg_url = f"{download_base}/{dmg_filename}"

    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    cask_path = os.path.join(base_dir, 'Casks', 'cliptide.rb')
    appcast_path = os.path.abspath(args.appcast_path) if args.appcast_path else os.path.join(base_dir, 'appcast.xml')
    os.makedirs(os.path.dirname(appcast_path), exist_ok=True)

    update_cask(cask_path, args.version, sha256_hash)
    update_appcast(appcast_path, args.version, dmg_url, file_size, args.notes, args.minimum_system_version, args.signature)

if __name__ == '__main__':
    main()
