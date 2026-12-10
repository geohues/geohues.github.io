# GeoHUES Website

Source for the GeoHUES research lab website at [geohues.github.io](https://geohues.github.io), built with Jekyll and hosted through GitHub Pages.

## Local development

```powershell
bundle install
bundle exec jekyll serve --config _config.yml,_config.dev.yml
```

The site is available at `http://localhost:4000`. Restart the server after changing `_config.yml` or `_config.dev.yml`.

## Repository structure

- `_pages/`: main website pages
- `_posts/`: blog posts
- `_publications/`, `_talks/`, `_teaching/`, `_portfolio/`: Jekyll collection content
- `_data/`: site data, navigation, and reusable author information
- `_includes/`, `_layouts/`, `_sass/`: templates and styles
- `assets/`: compiled JavaScript, CSS, and fonts
- `images/` and `files/`: media and downloadable files
- `markdown_generator/`: scripts and notebooks for generating publication and talk pages
- `talkmap/`: generated Leaflet talk-location map

## Content editing

Pages are Markdown or HTML files with YAML front matter. Collection entries use the `title`, `collection`, `permalink`, and other fields expected by the corresponding layout in `_layouts/`.

Use these directories for common updates:

- Lab and author details: `_config.yml` and `_data/authors.yml`
- Navigation: `_data/navigation.yml`
- Main pages: `_pages/`
- Publications: `_publications/`
- Talks: `_talks/`
- Teaching and projects: `_teaching/` and `_portfolio/`

Before submitting a change, preview it locally and verify links, images, and front matter. The generated `_site/` directory should not be committed.

## Updating publications

Maintain peer-reviewed publications in `files/CV/CV_Prakhar_v1.tex`, inside the `Publications (peer-reviewed)` section.

Regenerate the website publication data with:

```powershell
& '.venv/Scripts/python.exe' markdown_generator/parse_latex_publications.py
bundle exec jekyll serve --config _config.yml,_config.dev.yml
```

The parser writes `_data/publications.json`. GitHub Actions runs the parser automatically before Jekyll builds.
