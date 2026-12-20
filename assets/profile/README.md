# Profile artwork

Static PNG artwork for the profile README, exported at 2x from `design/profile.figcraft`. One set works on both GitHub themes; each image has a mobile composition that the README selects with `<picture>` at `max-width: 600px`.

- `banner.png`, `banner-mobile.png`: name, location, tech stack logos, vertical katakana name.
- `project-equran*.png`, `project-hoyolab-mcp*.png`: project cards, each linked to its repository.
- `contact*.png`: contact card, linked to the email address.

To change the artwork, edit the frame on the Assets page in FigCraft, export it at 2x with the same file name, and run `python3 scripts/verify-profile.py` (requires Pillow from `scripts/profile-requirements.txt`).

Tech logos come from [Simple Icons](https://simpleicons.org) (CC0). Trademarks belong to their owners. The eQuran icon comes from the eQuran repository.

The activity chart remains an external image from github-profile-summary-cards. Its data and refresh timing belong to that service. Text links to the contribution overview and repositories remain available if the chart fails to load.
