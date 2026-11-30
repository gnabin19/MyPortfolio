# MyPortfolio
<div align="center">

# NG · Nabin Gupta

### Presence, in every frame.

An editorial model portfolio built around photography, movement and character.

**Next.js 16 · React 19 · TypeScript**

[View portfolio](https://nabin-gupta-portfolio.leafy-drake-0970.chatgpt.site) · [Explore the source](app/page.tsx)

<img src="public/photos/42.webp" alt="Nabin Gupta — studio portrait" width="280" />

</div>

## The experience

- Cinematic hero with floating portrait panels and pointer lighting.
- Stacked photo albums and a filterable archive of 57 photographs.
- Rotating 3D photo exhibition with pointer and touch controls.
- Interactive colour-to-monochrome portrait reveal.
- Model measurements with unit switching and studio views.
- Two-sided casting card, JPG download and print-ready page.
- Optimized photo downloads, responsive layouts and reduced-motion support.

## Run locally

Requires Node.js 22 or newer and npm.

```sh
npm ci
npm run dev
```

Open [localhost:3000](http://localhost:3000).

```sh
npm run typecheck  # TypeScript validation
npm run build      # Production static export in out/
```

## Project map

| Path | Purpose |
| --- | --- |
| `app/page.tsx` | Main page, navigation, photo archive and enquiry form |
| `app/experience.tsx` | Hero, carousel, albums, portrait reveal and casting card |
| `app/globals.css` | Visual design, motion and responsive layouts |
| `app/photos.json` | Photo categories and metadata |
| `public/photos/` | Optimized WebP photographs |
| `public/downloads/` | Ready-to-download albums and casting card |
| `public/casting-card.html` | Dedicated casting card download and print page |
| `scripts/create-downloads.py` | Regenerates photo archives and casting card |

## Customize

Edit the biography, measurements and booking details in `app/page.tsx` and `app/experience.tsx`. Update photo categories in `app/photos.json`; the numbered files in `public/photos/` correspond to those IDs.

To rebuild download assets:

```sh
python3 -m pip install Pillow
python3 scripts/create-downloads.py
```

If no supported system font is found, set `NG_FONT_PATH` to a TrueType font file.

## Deployment

The project exports static files to `out/`. Deploy that directory to a static host such as Vercel, Netlify or Cloudflare Pages. The `.openai/hosting.json` manifest also retains the existing Sites deployment configuration. Update `metadataBase` in `app/layout.tsx` when changing the production domain.

The linked Sites deployment may require owner access. The custom domain `nabingupta.com.np` is not yet connected.

## Booking and media

The enquiry form prepares an email draft through the visitor’s email application. It does not store submissions or send mail from a server. The visitor sends the prepared draft themselves.

The 3D exhibition uses photographic panels in CSS perspective. The portrait reveal applies a monochrome treatment to the same photograph.

Source photographs and identity documents outside this project are excluded. Environment files, dependencies, build output, local caches and private key files are ignored by Git.

All photographs and personal branding remain the property of their respective owners. No license to reuse the photography is granted by this repository.

The casting card uses a magazine-inspired cover and six-photo contact sheet; the downloaded JPG and printable page share the same generated spread.
