# Nabin Gupta — model portfolio

Next.js 16, React 19, TypeScript. Static export, no database or paid API required.

## Development

Run `npm ci` then `npm run dev`. Production: `npm run build`; deploy `out/` to any static host. Run `npm run typecheck` for type validation.

## Content

All 57 provided portfolio photos are optimized as WebP in `public/photos/`, with categories in `app/photos.json`. Original photos and identity documents are outside this project and are not deployed. No account password is stored in the source.

Booking contacts come from the supplied React draft: gnabin979@gmail.com, +44 7344 847656, @i_am_nabin. Confirm these before public launch. The separate account-setup email is not displayed. Age follows the user's stated date of birth (27 February 2005). Height is interpreted as 5 feet 8 inches, consistent with the supplied draft's 173 cm; confirm because '5.8 ft' can also mean decimal feet. UK shoe sizing follows the supplied draft.

The booking form opens a mailto draft. The visitor must send it through their email app. No server delivery or database is configured. The Get casting card button opens a dedicated page with a high-resolution JPG and browser Print / Save as PDF. All card photos use complete framing. Download albums are prebuilt JPEG ZIP files; regenerate with `python3 -m pip install Pillow` followed by `python3 scripts/create-downloads.py`. Set `NG_FONT_PATH` to a TrueType font path if your system font is not detected.

## 3D

The cinematic hero uses floating perspective panels and a pointer spotlight. A draggable 3D CSS photo carousel, stacked albums, reveal transitions, hover effects and a flipping casting card add motion. A pause control and reduced-motion support are included. It is not a reconstructed 3D body. For an accurate likeness, capture a dedicated scan in Polycam Photogrammetry: https://learn.poly.cam/hc/en-us/articles/28271869062420-How-to-Capture-a-Person . Use complete overlapping coverage around a still subject under even light. A future GLB asset can be integrated as an optional viewer. Existing varied-pose portfolio pictures are unsuitable for an accurate full-body reconstruction.

## Domain

The hosting manifest records the Sites project. nabingupta.com.np has not been connected; wait for registrar verification and configure DNS with the chosen host's records. The exported site is portable to Vercel, Netlify, or Cloudflare Pages.

## Page order

Hero → interactive colour / monochrome portrait study → spatial gallery → albums → work archive → measurements and studio studies → combined bio and casting card → contact → footer. Header navigation follows the same document order.

Section links align the section beginning with the viewport; the header is not fixed, so no header offset is applied. Album navigation waits for the selected photo set to render before scrolling.

The portrait study offers a keyboard-accessible colour / monochrome reveal using one supplied studio photograph. It does not add a second enquiry form.
