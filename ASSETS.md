# Asset organization

Use the following locations for website files:

```text
assets/
  css/       Compiled CSS and theme stylesheets
  fonts/     Web fonts
  js/        JavaScript source and compiled bundles

images/
  brand/     Logos and site identity (planned migration)
  members/   Lab member photos
  news/      News photos, grouped by year
  research/  Research figures and project images

files/
  papers/    Publication PDFs
  presentations/  Slides and presentation files
  datasets/  Public datasets and download archives
```

## Naming conventions

- Use lowercase filenames where practical.
- Separate words with hyphens, not spaces or underscores.
- Include a date in news files: `YYYY-MM-DD-short-description.jpg`.
- Preserve the original resolution for source photos; do not commit duplicate exports for the same image.
- Use meaningful image alt text in Markdown or YAML data.

## News images

Store News photos under `images/news/YYYY/`. Prefer one primary image per entry and add additional images to the `images` list in `_data/news.yml`.

## Member images

Store Member photos under `images/members/` and reference them with `/images/members/filename.jpg` in `_data/members.yml`.

## Research images

Store project figures under `images/research/` and reference them with `/images/research/filename.png` in `_data/research.yml`.

## Downloads

Store documents under `files/` by content type. Reference them with absolute site paths such as `/files/papers/paper1.pdf`.
