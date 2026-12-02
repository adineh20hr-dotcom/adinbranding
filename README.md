# آدین برندینگ (Adinbranding)

A complete, production-ready static website for a personal development, self-awareness,
personal branding and business-growth practice — written in Persian (RTL) with a purple
brand identity.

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
        ├── hero-reference.jpg  # uploaded brand reference, used in the hero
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
| Canvas | `#F8F5FC` | Page background |
| White | `#FFFFFF` | Cards, surfaces |
| Soft lilac | `#E8DDF8` | Tinted sections, washes |
| Lavender | `#A98BE8` | Numbers, ornaments, muted accents |
| Royal violet | `#7846C8` | Gradient start, hover states |
| Primary | `#6A35B8` | Links, labels, focus rings, buttons |
| Deep purple | `#452078` | Gradient end, dark sections, footer |
| Ink | `#241041` | Headings (purple-black, never pure black) |

- **Language & direction:** Persian (`lang="fa"`, `dir="rtl"`), logical CSS properties
  throughout; arrows are mirrored with `scaleX(-1)`
- **Type:** Vazirmatn (300–800) for both headings and body — one family, weight and
  scale carry the hierarchy. No `letter-spacing` or `text-transform`, which break
  Arabic-script joining
- **Numerals:** Persian digits (`۰۱`–`۰۴`, `۱۲`, `۱۴۰۵`) in all visible copy
- **Grid:** Asymmetric editorial layout, 1 px hairline separators in `--line` purple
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
