# manim-render

Render Manim scenes on GitHub Actions. Nothing to install locally: commit a scene, let the runner render it, download the MP4 from the run.

## Files

- `scene.py` - the scenes. `TestScene` (shapes + text) and `ArabicScene` (Arabic text with Noto Sans Arabic).
- `.github/workflows/render.yml` - installs Manim on an Ubuntu runner, renders, checks the output, uploads `renders/*.mp4` as the `manim-render` artifact.

## Run it

1. Edit `scene.py` or add a scene class.
2. Commit to `main`. A run starts by itself when `scene.py` or the workflow changes.
   To render on demand: **Actions -> Render Manim -> Run workflow**.
3. Open the finished run and download `manim-render` from the **Artifacts** section. It is a zip holding the MP4s.

## Quality

The workflow renders at `-qm` (1280x720, 30fps). Change the flag in the render step for other sizes:

- `-ql` 854x480, 15fps (fastest)
- `-qm` 1280x720, 30fps
- `-qh` 1920x1080, 60fps (about 2-3x slower)

## Limits on the free runner

2 CPU cores, 7 GB RAM, no GPU, and a 25-minute job timeout. Simple 2D scenes render in seconds. Long scenes or heavy 3D work need a self-hosted runner.

## Arabic

Pango shapes Arabic correctly on the runner with `fonts-noto-core` installed. `Text("...", font="Noto Sans Arabic")` comes out joined and right-to-left, and mixed Arabic/Latin lines get correct bidi ordering.
