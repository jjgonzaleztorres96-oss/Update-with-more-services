# Cornerstone Pro Painting website

Static HTML/CSS/JS site deployed on Vercel (`cleanUrls: true`, `trailingSlash: false`, bare domain redirects to `www`).

- Before any SEO or content work, read `docs/SEO-PLAYBOOK.md`. It holds the verified rules, the site's known risks and the priority actions. When you confirm something new, add it there with a source and date.
- Internal links use clean URLs (`href="services"`, not `services.html`).
- Every public page has exactly one self-referencing canonical (`https://www.cornerstonepropainting.com/<slug>`) and an entry in `sitemap.xml`. Update `lastmod` only for significant changes.
- Two git remotes: `origin` (jaygonzalez-arch/Website-corner) and `deploy` (the repo Vercel builds from). Going live means pushing `main` to both.
