"""Check a local ontology download before opening it in Protégé.

Usage:
    python verify_matsci_owl.py "C:\\path\\to\\matsci-v10-literature-enriched.owl"
"""
import hashlib
import sys
from pathlib import Path
from xml.etree import ElementTree as ET

EXPECTED_SIZE = 163_983_624
EXPECTED_SHA256 = "8b3a7c0fe15b216e8abe7719079d3f41da7f396d67ccd9b6db6241c067eecb33"

def main():
    if len(sys.argv) != 2:
        raise SystemExit('Usage: python verify_matsci_owl.py "C:\\path\\to\\matsci-v10-literature-enriched.owl"')
    path = Path(sys.argv[1]).expanduser()
    if not path.is_file():
        raise SystemExit(f"File not found: {path}")
    print("File:", path.resolve())
    print("Bytes:", path.stat().st_size, '(expected:',EXPECTED_SIZE,')')
    with path.open("rb") as f:
        start = f.read(160)
    print("First 160 bytes:", repr(start))
    sha = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(8 * 1024 * 1024), b""):
            sha.update(block)
    actual = sha.hexdigest()
    print("SHA-256:", actual)
    print("Matches verified file:", actual == EXPECTED_SHA256)
    if start.startswith(b"version https://git-lfs.github.com/spec/v1"):
        print("Problem: this is a Git LFS pointer, not the ontology bytes.")
    elif start.lstrip().lower().startswith((b"<!doctype html", b"<html")):
        print("Problem: the file is an HTML download or error page.")
    elif start.startswith(b"PK\x03\x04"):
        print("Problem: the file is a ZIP archive, not extracted RDF/XML.")
    elif start.lstrip().startswith(b"@prefix"):
        print("Problem: the file contains Turtle text, not RDF/XML (try .ttl).")
    elif not start.startswith((b"<?xml", b"<rdf:RDF", b"\xef\xbb\xbf<?xml")):
        print("Problem: unexpected beginning for this RDF/XML file.")
    if actual != EXPECTED_SHA256:
        print("The file differs from the verified ontology. Re-extract the supplied ZIP before opening in Protégé.")
        return
    print("Beginning, size, and hash match the validated file.")
    # Parse using event streaming so large files do not require an in-memory tree.
    try:
        parser = ET.iterparse(path, events=("end",))
        for _, element in parser:
            element.clear()
    except ET.ParseError as error:
        print("XML parse FAILED:", error)
        return
    print("XML is well-formed. (OWLAPI/Protégé reasoning is not tested.)")

if __name__ == "__main__":
    main()
