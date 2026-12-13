# Statistics and interpretation

Current metrics are exported from the 54 reviewed documents. See data/statistics.json for the exact definitions and source queries. The website displays the same metric categories as the former site, recomputed for the current corpus:

- Printed wheel type labels, documents and application annexes/supporting parts.
- Application/source rows by represented brand or explicitly stated steel-wheel manufacturer.
- Documented rim width/diameter pairs per group.
- Codes keyed by namespace, codes with at least one literal and codes with no literal.
- Reviewed rework-profile rows.
- PDF pages, tables and cells.
- Proven vehicle makes and rows whose make remains unproven.

A printed type label containing a size is not silently merged into a commercial wheel model. A row containing five tyres is still one physical application row. A code with at least one literal is not a blanket statement that its scope is resolved in every row.

Steel-wheel manufacturer groups ALCAR WHEELS and KROMAG are based on their explicit Hersteller lines, not guessed from a distribution folder. The generic printed type 15-ZOLL remains a generic source type label.

The previous public site's 26 models / 414 annexes / 22,343 vehicle rows / 1,296 codes / 9,377 profiles are preserved in docs/source-site-capture.json as a dated source-site snapshot. They are not active counts of this new corpus and are not added to the 54-document statistics. The old model metric and the new literal-type metric are deliberately defined differently; they should not be read as a direct coverage percentage.

The precise current figures are generated, not manually entered into the page.
