# shoessmile

Sale pages for Shoes Smile Shoe Cleaning Powder, one page per Amazon AU pack:

| Page | Pack | ASIN |
| --- | --- | --- |
| `shoe-cleaning-powder.html` | Single sachet | B0HDC34KTR |
| `shoe-cleaning-powder-5-pack.html` | 5 Pack | B0HDBZ4NKT |
| `shoe-cleaning-powder-10-pack.html` | 10 Pack | B0HCTLCY1M |
| `index.html` | Pack chooser linking to the three pages | |

Every buy button links to the pack's listing on amazon.com (product facts were taken from the Amazon AU listings). The pages show no prices.

Colours, type and components follow the Shoes Smile design system: https://claude.ai/artifact/CotdU3Er4cCs5MvMhxJABk

## Editing

The HTML pages are generated. Change copy or product facts in `scripts/build.py` and styles in `assets/css/styles.css`, then rebuild:

```
python scripts/build.py
```

## Preview

```
python -m http.server 5173
```

Then open http://localhost:5173/.

## Deploying

Live at https://shoessmile.store, a PHP/HTML website on the Hostinger Business Web Hosting plan. https://shoessmile.online and https://shoessmile.shop are parked domains on the same website (hPanel → shoessmile.store → Domains → Parked domains), so they serve the same files and one upload updates all three.

1. `python scripts/build.py`
2. `python scripts/package.py` writes `dist/shoessmile-site.zip`, which holds only the pages, `assets/` and `.htaccess`.
3. In hPanel, open shoessmile.store → File Manager, upload the zip to `public_html` and extract it with "Overwrite existing files" on. Set the destination to the home folder and the folder name to `public_html`. Then delete the zip.

`.htaccess` redirects http to https and www to the bare domain on whichever domain was requested, and returns 404 for repo tooling paths. Every page names `https://shoessmile.store` as canonical.
