# Generator: North Jax Mobile Mechanic design preview (RGWebD)
- `python3 build.py` writes the static site to `../site` (data in `data.py`, `data_svc.py`; pages in `b1_core.py`–`b4_pages.py`; CSS in `css1.css` + `css2.css`; JS in `main.js`).
- `logo.py` builds the NS Jax logo system (SVG + PNG) with fontTools glyph paths (Archivo, wdth 125) and cairosvg.
- Photos come from the business's Google Business Profile; `process.py` crops/blurs and exports WebP.
