# VARA Vastu · 3D Home Explorer

Concept design by VARA Vastu. Ten interactive 3D concept homes (1/2/3/4 BHK and a duplex, with and without balconies) laid on the 16-zone chakra.

- `index.html` – the built page (open directly or publish). Proprietary reference data is embedded **only as AES-256-GCM ciphertext**.
- `src/template.html` – page source; `src/plans.js` – the 10 layouts (metres from the NW corner).
- `assets/` – VARA Vastu logo files (light and ink variants).
- `build.py` – rebuilds `index.html`. The proprietary JSON is deliberately not in this repository:
  `VARA_PASSWORD=... python3 build.py /path/to/proprietary.json`

## Virtual walkthrough (`tour.html`)
First-person, true-scale walkthrough of units **2206** and **2404** (Radiant Breeze), measured from the developer brochure at 1200 dpi (57.5 px = 1 m; areas match the brochure within wall allowance).
- Walk (mouse-look / WASD / touch joystick, collision with walls & furniture, live step counter at an adjustable stride), Dollhouse view, guided ▶ Tour, optional WebXR (VR headset).
- Furnished to standard sizes (king 1.95 × 2.10 m, queen 1.65 × 2.08 m, 3-seat sofa 2.3 m, 6-seat table 1.6 m, 0.6 m kitchen and wardrobe depths).
- Space report per room: free floor %, narrowest unavoidable gap on the route from the front door (widest-path analysis on a 5 cm grid), steps from the front door, and a clearance map (≥0.9 m / ≥0.75 m / ≥0.6 m / too narrow).
- `tour.html?capture=1` exposes `window.__tour.render(t)` for frame-accurate video export.

## Plan Mapper (`mapper.html`)
Five steps, each with Undo, Reset step and Delete layout: **Upload** a plan (image or PDF) → **Outline** the outer boundary corner by corner → **Sections**: pick each room from the list (auto colour), tap inside it to fill to its walls or draw its shape, add wall lines where the plan is open, and drag the magenta entrance arrow; anything not marked is treated as absent → **Align**: rotate to the exact degree (drag, slider, ±1°/±5°, arrow keys, a compass reading or a 16-point facing) and state the margin → **Report**: centre, 16-zone coverage per section, 32-pada entrance, indicative compliance index, and a re-run at ±margin to flag borderline findings. Reports save on the device (IndexedDB), export/import as files and print to PDF. Plans never leave the browser; proprietary content stays encrypted (same vault as the explorer).
