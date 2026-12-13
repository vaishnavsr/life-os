# Changelog: Strategy Tools

Newest first. Versions follow [Semantic Versioning](https://semver.org/). The full Life OS changelog is in the repository root.

---

## Strategy Tools 0.1.0 (2026-12-13)

### Added
- **Value Driver Mapper** skill: maps the value driver tree for any company, in any industry and country, from first principles and the ten rules in `references/vdt-rules.md`. Company-wide or focused scope, a "how it funds itself" variant for not-for-profits and government, a self-check, and benchmarking against the company's own history and its peers.
- Outputs: a visual schematic (SVG, PNG, PDF), a half-page "how the company makes money" summary, and a structured JSON outline other skills can build on. Optional Freeplane `.mm` export, with live formulas on request.
- Scripts: `render_tree.py` (picture), `write_mm.py` (Freeplane), `check_outline.py` (mechanical self-check). Python 3 standard library only; PNG and PDF need Chrome, Chromium or rsvg-convert.
- Five anonymised worked examples (energy retail, gas retail, metering services, signage printing, private health insurance) with notes.

### Known limitations
- **Peer benchmarks are not yet working in tests.** In two test runs (a UK electricity network and a US restaurant chain), the skill built each tree and compared it with the company's own history, but no peer figures were found, so the peer half of the benchmark was left empty and flagged. Treat peer comparisons as unreliable until this is fixed.
