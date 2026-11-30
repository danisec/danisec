# Profile artwork

The four banner GIFs play once for 2.4 seconds and retain their final frame. The name is present and unchanged in every frame. PNG files are the static final compositions. The README selects artwork by viewport, color scheme, and reduced-motion preference.

To regenerate the banners, install `scripts/profile-requirements.txt` in a Python environment, then run `python3 scripts/render-profile.py`. Pass `--font /path/to/DejaVuSans-Bold.ttf` if the font is installed elsewhere. Pillow and DejaVu Sans Bold are required. Existing font files are used only during generation; the rendered images contain no remote font dependency.

The activity chart remains an external image from github-profile-summary-cards. Its data and refresh timing belong to that service. Text links to the contribution overview and repositories remain available if the chart fails to load.
