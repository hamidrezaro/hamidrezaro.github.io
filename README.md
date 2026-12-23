# Seyed Hamid Reza Roodabeh

[hamidrezaro.dev](https://hamidrezaro.dev/) is a static GitHub Pages site. The HTML, local font, figures, and PDFs are checked in. GitHub Pages serves them directly via `.nojekyll`. Keep `CNAME` for the custom domain.

## Local preview

Run `python -m http.server 8000 --bind 127.0.0.1` from the repository root and open [the local site](http://127.0.0.1:8000/). On Windows, use `py` if needed.

## Updating the site

- Edit `_source/profile.json` for contact details, education, skills, and experience.
- Edit `_source/papers.json` for publications. Keep the existing slugs for incoming links. Each entry uses a PDF under `files/` and two WebP figures in `assets/figures/`, named `KEY.webp` and `KEY-small.webp`.
- Edit `_source/build.py` for the biography, selected papers, and page structure. This script generates all HTML, citation metadata, aliases, and the sitemap using Python 3.9 or later.
- Edit `assets/site.css` and `assets/theme.js` directly for styling and theme behavior. DM Sans is bundled under the [SIL Open Font License](assets/fonts/OFL.txt).

Run the HTML build after changing the source. To refresh the downloadable CV as well, install ReportLab and run the PDF script.

```sh
python _source/build.py
python -m pip install reportlab
python _source/cv_pdf.py
```

Inspect the rendered site and CV, then commit the source and generated files together. Pushing to `master` updates GitHub Pages.
