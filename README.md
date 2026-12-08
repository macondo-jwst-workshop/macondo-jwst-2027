# Macondo JWST School 2027 — Hands-on Tutorials

**Unveiling the Universe in the JWST Era**
COSPAR Capacity-Building Workshop · Bucaramanga, Santander, Colombia · 1–12 March 2027

🌐 Workshop website: <https://colombianjwstworks.wixsite.com/macondo-cospar>
✉️ Contact: colombianjwstworkshop@gmail.com

---

This repository holds the **hands-on tutorials** of the Macondo JWST School, organised by
**JWST instrument**. Each lecturer adds their material to the folder of the instrument they teach,
through a pull request.

| Folder | Instrument | Lecturer | Notebooks |
|---|---|---|---|
| [`NIRCam/`](NIRCam) | Near-Infrared Camera | *TBA* | *coming soon* |
| [`NIRSpec/`](NIRSpec) | Near-Infrared Spectrograph | *TBA* | *coming soon* |
| [`MIRI/`](MIRI) | Mid-Infrared Instrument | *TBA* | *coming soon* |
| [`NIRISS/`](NIRISS) | Near-Infrared Imager and Slitless Spectrograph | *TBA* | *coming soon* |

New to JWST data? Start with the worked example
[`template/example_getting_started.ipynb`](template/example_getting_started.ipynb)
[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/macondo-jwst-workshop/macondo-jwst-2027/blob/main/template/example_getting_started.ipynb):
it searches the MAST archive, downloads a JWST spectrum and plots it.

## What every notebook looks like

All tutorials follow the same outline, so you always know where you are:

1. **Goals** – what you will learn and the final result.
2. **Setup** – imports and paths.
3. **Get the data** – download public JWST data, usually from [MAST](https://mast.stsci.edu).
4. **Inspect** – open the files and understand their structure.
5. **Analysis** – the science steps.
6. **Final result** – a figure you should be able to reproduce.
7. **Exercises & going further.**
8. **References.**

## Quick start for participants

### Option A — in the cloud (no installation)
Click an **Open in Colab** badge. The first cell installs what is missing.

### Option B — on your own computer (recommended)

1. Install [Miniforge](https://github.com/conda-forge/miniforge) and [Git](https://git-scm.com/downloads).
2. Get the tutorials and create the environment:

   ```bash
   git clone https://github.com/macondo-jwst-workshop/macondo-jwst-2027.git
   cd macondo-jwst-2027
   conda env create -f environment.yml
   conda activate macondo-jwst
   python scripts/check_environment.py
   ```

3. Open the folder in VS Code (pick the `macondo-jwst` kernel) or run `jupyter lab`.
4. Before each session, get the latest material: `git pull`.

> **Data are not stored in this repository.** Each notebook downloads what it needs into a local
> `data/` folder that Git ignores. Some JWST files are hundreds of MB: if your connection is slow,
> run the download cells **before** the session.

## Repository layout

```
macondo-jwst-2027/
├── NIRCam/  NIRSpec/  MIRI/  NIRISS/   ← one folder per instrument (lecturers add notebooks here)
│   ├── README.md                       ← lecturer, topic, run time, data size
│   ├── <INSTRUMENT>_<topic>.ipynb
│   └── figures/                        ← final plot(s)
├── template/
│   ├── template.ipynb                  ← copy this to start a tutorial
│   └── example_getting_started.ipynb   ← worked example
├── macondo_utils/                      ← shared helpers (MAST download, paths, plot style)
├── scripts/                            ← environment and notebook checks
├── environment.yml / requirements.txt
└── CONTRIBUTING.md                     ← guide for lecturers
```

## For lecturers

See **[CONTRIBUTING.md](CONTRIBUTING.md)**: fork or branch, copy the template into your instrument
folder, follow the outline, and open a pull request.

## Acknowledgements

This workshop is a COSPAR Capacity-Building activity. It uses observations made with the
NASA/ESA/CSA James Webb Space Telescope, obtained from the Mikulski Archive for Space Telescopes
(MAST) at the Space Telescope Science Institute, which is operated by the Association of
Universities for Research in Astronomy, Inc., under NASA contract NAS 5-03127 for JWST.

## License

Code: [MIT License](LICENSE). Tutorial text and figures may be reused with attribution to the
Macondo JWST School 2027.
