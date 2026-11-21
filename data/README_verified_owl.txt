Validated file: matsci-v10-literature-enriched.owl
RDF/XML, UTF-8
Byte length: 163983624
SHA256: 8b3a7c0fe15b216e8abe7719079d3f41da7f396d67ccd9b6db6241c067eecb33

This copy passed a complete XML streaming parse with lxml.
The accompanying ZIP is a transport wrapper; EXTRACT the .owl file before opening it in Protégé.

Check locally (Windows PowerShell):
    Get-Item ".\matsci-v10-literature-enriched.owl" | Select-Object Name,Length
    Get-FileHash ".\matsci-v10-literature-enriched.owl" -Algorithm SHA256
    Format-Hex -Path ".\matsci-v10-literature-enriched.owl" | Select-Object -First 5

Or run:
    python verify_matsci_owl.py ".\matsci-v10-literature-enriched.owl"

The first text bytes must be:
    <?xml version="1.0" encoding="utf-8"?>
    <rdf:RDF

If the copy does not match the checksum, re-extract the validated ZIP.
If the hash matches but Protégé still fails, ensure you opened the extracted OWL and not a similarly named file; check Protégé logs and available Java memory. This ontology is approximately 156 MiB and includes many individual assertions, making it resource intensive to load.
