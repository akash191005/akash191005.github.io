# Akash Mukherjee portfolio + blog

## Initial setup
Upload **all contents** of this package to your existing `akash191005.github.io` repository, keeping the `.github/workflows/pages.yml` and `scripts/build_blogs.py` paths. Keep your existing `assets/background.jpg` and `assets/profile.jpg` (the ZIP does not overwrite them unless you upload a replacement). Keep your existing `Akash Mukherjee Resume.pdf` in the root if you already uploaded it.

**Important: GitHub Pages Settings → Pages → Build and deployment → Source: GitHub Actions.** The new workflow is required to turn Word documents into published articles. Previously you used `Deploy from a branch`; change it once.

## Publish a blog post
1. Open `blog/Blog-1/` (or `Blog-2/`, `Blog-3/`, etc.).
2. Upload a `.docx` file. Its filename is the article title. Example: `Why I Love Space.docx` → `Why I Love Space`.
3. Upload a cover image into `pics/` named `cover.jpg`, `cover.png`, or `cover.webp`.
4. Commit. In GitHub → Actions, wait for `Publish portfolio and Word blogs` to finish.
5. The post appears in the Blog tab, highest numbered folder first. Blog-3 appears before Blog-2 and Blog-1.

Only `.docx` is supported, not legacy `.doc`. The importer supports paragraphs and Word heading styles; advanced Word layouts, embedded photos, tables, footnotes, and hyperlinks inside the document are not yet converted. Use the `pics/` folder for the cover image.

The blog lives in the **same index.html** with URL fragments such as `#blog` and `#blog/Blog-3`. The main page remains scrollable; the blog view replaces it until visitors click `Go Back to Main`.

## Note on uploads
GitHub's web interface may not upload entire folders reliably. Create `Blog-3/pics/.gitkeep` with **Add file → Create new file**, then upload the DOCX into `Blog-3` and cover into `Blog-3/pics`.
