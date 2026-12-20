# Slate Editorial

## Approved direction

A calm, typographic profile in the existing slate-blue identity with one Japanese editorial accent. The banner shows the name, location, and the real tech stack as official monochrome logos. The katakana name runs vertically along the right edge, like the spine of a manga volume. Project cards carry each project's real identity: the eQuran app icon and the MCP mark. Decorative effects (halftone, speed lines, stamps, episode numbers, accent bars, motion) were tried and removed to keep the page quiet and credible.

## Audience and scene

A developer or recruiter opens the profile on a phone in daylight or a laptop in a dim room and scans for who Dani is, what Dani builds, and a relevant repository. The artwork uses one dark slate surface that reads on both GitHub themes, so there is a single set of images instead of light and dark variants.

## Color

- Surface #18263D, raised tile #22334F, hairline #2E4263
- Primary ink #F4F7FF, secondary ink #AFC5FF, logo ink #E6EDFF
- Text contrast on the surface: #F4F7FF is 14.2:1, #E6EDFF is 13.0:1, and #AFC5FF is 8.9:1 (all pass WCAG AAA).
- GitHub's own theme handles the reading surface around the images.

## Typography

- Display: Noto Sans CJK JP Black for the name, project titles, and the contact email.
- Supporting text and katakana: Noto Sans CJK JP Medium or Bold.
- Metadata (repo paths, chips): JetBrains Mono Medium.
- README body text stays Markdown so links, zoom, search, and screen readers follow GitHub.

## Layout

Banner, introduction, selected projects, technologies, activity, and contact. Each project is a linked card image followed by a Markdown description and text links. Section headings carry a small kanji label in `<sub>` (作品, 技術, 活動, 連絡). No layout tables, so content reflows at narrow widths.

## Artwork

| File | Size (2x) | Use |
| --- | --- | --- |
| `banner.png` / `banner-mobile.png` | 1920×600 / 960×480 | Profile header |
| `project-*.png` / `project-*-mobile.png` | 1920×400 / 960×288 | Project card, linked to its repository |
| `contact.png` / `contact-mobile.png` | 1920×288 / 960×256 | Contact card, linked to `mailto:` |

Every image is static PNG under 50 KB. `<picture>` serves the mobile composition at `max-width: 600px`. Tech logos come from Simple Icons (CC0); trademarks belong to their owners.

## Source

The design source is `design/profile.figcraft` (FigCraft). Pages: Components (Logo variant set, Tile, Chip, Project card, Project card / Mobile), Assets (export frames), and Preview · GitHub (dark and light mockups). Export each Assets frame at 2x into `assets/profile/`, then run `python3 scripts/verify-profile.py`.
