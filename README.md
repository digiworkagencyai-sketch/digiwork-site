# Digiwork site source

The live site (branch `main`) is generated from these files. Don't edit `main` by hand.

- `build/content.py`: every word on the site (services, industries, locations, FAQs, checklist)
- `build/build.py`: page templates, SEO tags, schema, sitemap, robots.txt, llms.txt
- `main` branch `assets/site.css` and `assets/site.js`: design system and behaviour; `CONFIG` at the top of site.js switches on WhatsApp, Calendly, Google Analytics and the Meta pixel

Build: `make.sh OUTDIR` (needs a checkout of `main` at /home/claude/digiwork-site for assets), then copy OUTDIR over `main`.
