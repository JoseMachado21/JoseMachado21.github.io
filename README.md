# José Machado — Professional portfolio

Static, bilingual site published on GitHub Pages from the repository root.
`index.html` is the English homepage and `pt.html` is the Portuguese version.
The pages have no client-side translation dependency.

## Edit and preview

1. Update both language strings in `site_content.py` for skills and projects.
   To add a project, add an entry to `PROJECTS` with a unique ID, both languages,
   and any existing images or links. Images and links are optional.
2. Update the shared layout and remaining page copy in `build.py`.
3. Run `python build.py` to regenerate the two HTML files, then
   `python -m http.server 8000` to preview them locally.
4. Commit the source and regenerated HTML together. GitHub Pages serves the
   committed files directly and requires no build command.

## Documents and images

- Replace `docs/cv.pdf` to update the CV without changing its download link.
- To restore the recommendation link, add the approved public copy as
  `docs/lz_proof.pdf` and regenerate both pages.
- The project screenshots come from Figure 10 in `docs/ReliveThePast.pdf`.
  The WebP portrait is derived from the original `docs/profile.jpg`.
- Technology marks come from Simple Icons and Devicon. Their licences are in
  `assets/icons/`. Brand marks belong to their respective owners.
