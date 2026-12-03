# VARA Vastu · 3D Home Explorer

Concept design by VARA Vastu. Ten interactive 3D concept homes (1/2/3/4 BHK and a duplex, with and without balconies) laid on the 16-zone chakra.

- `index.html` – the built page (open directly or publish). Proprietary reference data is embedded **only as AES-256-GCM ciphertext**.
- `src/template.html` – page source; `src/plans.js` – the 10 layouts (metres from the NW corner).
- `assets/` – VARA Vastu logo files (light and ink variants).
- `build.py` – rebuilds `index.html`. The proprietary JSON is deliberately not in this repository:
  `VARA_PASSWORD=... python3 build.py /path/to/proprietary.json`
