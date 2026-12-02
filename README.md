# Adin Branding

A complete, production-ready static website for a personal development, self-awareness,
personal branding and business-growth practice.

Built with semantic HTML5, a single modular stylesheet and a small vanilla JavaScript file.
No build step, no framework, no dependencies — upload and it runs.

---

## Project structure

```
/
├── index.html              # Homepage (all sections)
├── favicon.svg             # Brand mark
├── .htaccess               # Apache config: compression, caching, security headers
├── css/
│   └── styles.css          # Design system + layout + responsive rules
├── js/
│   └── main.js             # Header state, mobile nav, reveals, slider, form
└── assets/
    └── images/             # Optimised WebP photography (all < 310 KB)
        ├── hero-portrait.webp
        ├── about-portrait.webp
        ├── service-development.webp
        ├── service-awareness.webp
        ├── service-branding.webp
        ├── service-business.webp
        ├── method-interior.webp
        ├── article-1.webp
        ├── article-2.webp
        ├── article-3.webp
        ├── avatar-1.webp
        ├── avatar-2.webp
        ├── avatar-3.webp
        └── cta-architecture.webp
```

---

## Deploying to DirectAdmin (public_html)

1. Log in to DirectAdmin → **File Manager**.
2. Open `domains/<your-domain>/public_html`.
3. Upload the **contents** of this folder — `index.html`, `favicon.svg`, `.htaccess`,
   `css/`, `js/` and `assets/` — keeping the folder structure exactly as it is.
   (If you upload a ZIP, use *Extract* inside `public_html`.)
4. Make sure the hidden `.htaccess` file is uploaded (enable *Show hidden files*).
   It adds gzip compression, browser caching and baseline security headers.
5. Visit `https://your-domain.com/` — `index.html` is served as the homepage.

All paths are relative (`css/styles.css`, `assets/images/…`), so the site works from
the domain root or from a subdirectory without any changes.

> The Base44 files (`docker-compose.base44.yml`, `.base44/`, `README.md`) are development
> tooling only. They are not needed on the hosting server and can be skipped.

---

## Design system

| Token | Value | Use |
| --- | --- | --- |
| Bone | `#F8F7F4` | Page canvas |
| Obsidian | `#1A1A1A` | Primary text, dark sections |
| Sandstone | `#A68B75` | Accents, active states, hover fills |
| Sandstone ink | `#7A6552` | Small text on light (AA contrast) |

- **Headings:** Playfair Display (serif), 30–62 px, fluid via `clamp()`
- **Body:** Inter (sans), 17 px, line-height 1.7
- **Grid:** 12-column asymmetric editorial layout, 1 px hairline separators
- **Motion:** IntersectionObserver reveal on scroll, grayscale→colour image hover,
  fully disabled under `prefers-reduced-motion`

## Sections

Header (fixed, blurred) · Hero (40/60 split) · Keyword strip · About · Philosophy ·
Services matrix · The Method (dark) · Journal · Testimonials (slider) · Final CTA · Footer

## Accessibility

- Semantic landmarks (`header`, `main`, `section`, `footer`, `nav`, `figure`)
- Skip-to-content link, visible `:focus-visible` rings, 48 px minimum tap targets
- WCAG 2.2 AA contrast for body and small text
- Slider and mobile menu are keyboard operable; live regions announce form status

## Local development

```bash
docker compose -f docker-compose.base44.yml up -d
# http://localhost:3000
```

The container serves the working tree directly, so every edit is visible on reload.
