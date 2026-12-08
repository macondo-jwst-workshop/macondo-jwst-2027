# Guide for lecturers: adding your hands-on tutorial

Thank you for preparing a hands-on session for the Macondo JWST School 2027! Each lecturer works in
the folder of their instrument and submits the material through a **pull request (PR)**.

| Instrument | Folder |
|---|---|
| NIRCam | `NIRCam/` |
| NIRSpec | `NIRSpec/` |
| MIRI | `MIRI/` |
| NIRISS | `NIRISS/` |

## 1. Get the repository

**Option A — fork (no permissions needed).** On GitHub click **Fork**, then clone *your* fork:

```bash
git clone https://github.com/<your-username>/macondo-jwst-2027.git
cd macondo-jwst-2027
```

**Option B — collaborator.** If the organizers added you as a collaborator, clone the main repository directly:

```bash
git clone https://github.com/macondo-jwst-workshop/macondo-jwst-2027.git
cd macondo-jwst-2027
```

Then create the environment and a branch for your work:

```bash
conda env create -f environment.yml
conda activate macondo-jwst
git checkout -b nirspec-tutorial            # use your instrument name
```

## 2. Create your notebook

```bash
cp template/template.ipynb NIRSpec/NIRSpec_exoplanet_transmission.ipynb
```

- Name notebooks `<INSTRUMENT>_<short_topic>.ipynb`. More than one notebook is fine.
- Run the notebook **from inside your instrument folder**; data go to `NIRSpec/data/` (ignored by Git)
  and the final figure to `NIRSpec/figures/`.
- Look at `template/example_getting_started.ipynb` for a complete worked example.

## 3. Follow the outline

Keep these section headings, in this order (the template already has them):

1. **Goals** – 3–5 bullet points and one sentence describing the final result.
2. **Setup** – all imports in one cell.
3. **Get the data** – download from a public archive *inside the notebook*
   (`macondo_utils.download_mast_products()` or `astroquery`). State the download size.
4. **Inspect** – open the files, show the relevant header keywords and data shapes.
5. **Analysis** – short cells, each preceded by a markdown explanation.
6. **Final result** – one clear figure, saved with
   `fig.savefig(FIG_DIR / f"{TUTORIAL}.png", dpi=150)`.
7. **Exercises & going further** – 2–4 open questions.
8. **References** – papers (with DOI or ADS link) and documentation.

Also fill in your instrument folder's `README.md` (lecturer, topic, run time, data size, final figure).

## 4. Rules

- **Never commit data files** (`.fits`, `.asdf`, `.h5`, …). `.gitignore` blocks the common ones.
  Try to keep the total download under ~500 MB and say how big it is.
- **Clear all outputs before committing** (VS Code: `…` → *Clear All Outputs*; Jupyter:
  *Edit → Clear Outputs of All Cells*). The final figure is committed as a PNG in `figures/` instead.
- The notebook must run **top to bottom** in a fresh `macondo-jwst` environment
  (*Restart kernel and run all*), ideally in under ~15 min excluding downloads.
- Only change files **inside your instrument folder**. If you need a new package, say so in the PR
  and add it to `environment.yml` and `requirements.txt`.

## 5. Check and open the pull request

```bash
python scripts/validate_notebooks.py        # checks notebooks are valid and outputs are cleared
git add NIRSpec/
git commit -m "NIRSpec: add exoplanet transmission tutorial"
git push -u origin nirspec-tutorial
```

On GitHub, click **Compare & pull request**, fill in the checklist, and submit. The automatic check
must pass (green tick). An organizer will review it, may ask for changes, and then merge it into `main`.
To update your PR, just commit and push again to the same branch.

**Deadline for tutorials:** *to be announced by the organizers.*
