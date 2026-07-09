# Step 1 — Set up your machine

DemoStudio uses three tools. You install them once, and everything else in the repo just works.

| Tool | What it does here | Needed for |
|---|---|---|
| **Node.js** (18+) | runs HyperFrames, which turns your HTML into video frames | everything |
| **ffmpeg** | encodes frames into an MP4 and muxes the sound on | everything |
| **Python 3** + numpy/soundfile/librosa | generates the sound kit and places the sound cues | the sound pass only |

You do **not** install HyperFrames separately. It runs through `npx`, which downloads and caches it
on first use. There is nothing to configure and no account to create.

## The fast way (recommended)

```bash
git clone https://github.com/LucaXav/DemoStudio.git
cd DemoStudio
./setup.sh
```

`setup.sh` checks what you already have, installs what's missing (via Homebrew on macOS, apt/dnf on
Linux), prefetches HyperFrames, generates the sound kit to prove the toolchain works, and tells you
what to do next. It is safe to run more than once.

If a step fails, the script prints the exact manual command to fix it. The most common one is
Homebrew not being installed on macOS: install it from [brew.sh](https://brew.sh) and re-run.

## The manual way

If you'd rather install things yourself:

**macOS**
```bash
brew install node ffmpeg
python3 -m pip install --user numpy soundfile librosa
```

**Linux (Debian/Ubuntu)**
```bash
sudo apt-get update && sudo apt-get install -y nodejs npm ffmpeg python3-pip
python3 -m pip install --user numpy soundfile librosa
```

## Verify it worked

```bash
node -v            # v18 or higher
ffmpeg -version    # any recent version
python3 -c "import numpy, soundfile, librosa; print('audio deps OK')"
npx --yes hyperframes@latest --version   # downloads HyperFrames the first time
```

Then render the bundled example end to end to confirm the whole pipeline runs on your machine:

```bash
./scripts/render.sh example --sound
open example/out/video-sound.mp4     # macOS. On Linux: xdg-open
```

If you get an ~11.5s video with four scenes and sound, you're ready. Continue to
[`HOW-IT-WORKS.md`](HOW-IT-WORKS.md).

## Troubleshooting

- **`npx: command not found`** — Node didn't install correctly. Re-run `./setup.sh` or install Node from
  [nodejs.org](https://nodejs.org).
- **`ModuleNotFoundError: numpy`** during the sound pass — the Python deps aren't on the interpreter
  `python3` resolves to. Run `python3 -m pip install --user numpy soundfile librosa` and retry.
- **librosa install is slow or fails** — it pulls in a few native deps. On macOS `brew install libsndfile`
  first; on Linux `sudo apt-get install -y libsndfile1`. You only need librosa for the sound pass, so you
  can build silent videos in the meantime.
- **The rendered video looks frozen** in a player — you skipped the re-encode. Always use
  `scripts/render.sh` (or run the ffmpeg re-encode yourself); HyperFrames writes sparse keyframes that
  some players show as a still.
