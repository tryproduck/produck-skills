#!/usr/bin/env bash
# DemoStudio — one-command environment setup.
# Checks for and installs the three tools DemoStudio uses (Node, ffmpeg, Python deps),
# then verifies everything works. Safe to re-run. See docs/SETUP.md for the manual version.
set -euo pipefail

BOLD=$'\033[1m'; GREEN=$'\033[32m'; YELLOW=$'\033[33m'; RED=$'\033[31m'; DIM=$'\033[2m'; OFF=$'\033[0m'
ok(){ echo "${GREEN}✓${OFF} $1"; }
info(){ echo "${DIM}→ $1${OFF}"; }
warn(){ echo "${YELLOW}!${OFF} $1"; }
die(){ echo "${RED}✗ $1${OFF}"; exit 1; }
have(){ command -v "$1" >/dev/null 2>&1; }

echo "${BOLD}DemoStudio setup${OFF}"
echo

OS="$(uname -s)"
PKG=""   # the system package manager we'll use for ffmpeg/node if missing
if [ "$OS" = "Darwin" ]; then
  have brew && PKG="brew" || warn "Homebrew not found. Install it from https://brew.sh then re-run, or install ffmpeg/node manually."
elif [ "$OS" = "Linux" ]; then
  have apt-get && PKG="apt" || { have dnf && PKG="dnf"; } || warn "No apt/dnf found; install ffmpeg/node with your package manager."
fi

# ---- 1. Node.js (>= 18) — runs HyperFrames via npx, no global install needed ----
if have node; then
  NODE_MAJOR="$(node -p 'process.versions.node.split(".")[0]')"
  if [ "$NODE_MAJOR" -ge 18 ]; then ok "Node $(node -v)"; else
    warn "Node $(node -v) is old (need >= 18)."; [ "$PKG" = "brew" ] && brew install node
  fi
else
  info "Installing Node.js"
  case "$PKG" in
    brew) brew install node ;;
    apt)  sudo apt-get update && sudo apt-get install -y nodejs npm ;;
    dnf)  sudo dnf install -y nodejs ;;
    *)    die "Install Node 18+ from https://nodejs.org then re-run." ;;
  esac
  ok "Node $(node -v)"
fi

# ---- 2. ffmpeg — encodes frames into an MP4 and muxes the sound ----
if have ffmpeg; then ok "ffmpeg $(ffmpeg -version | head -1 | awk '{print $3}')"; else
  info "Installing ffmpeg"
  case "$PKG" in
    brew) brew install ffmpeg ;;
    apt)  sudo apt-get update && sudo apt-get install -y ffmpeg ;;
    dnf)  sudo dnf install -y ffmpeg ;;
    *)    die "Install ffmpeg (https://ffmpeg.org/download.html) then re-run." ;;
  esac
  ok "ffmpeg installed"
fi

# ---- 3. Python 3 + audio libs — only needed for the sound pass ----
if have python3; then ok "$(python3 --version)"; else die "Install Python 3 (https://python.org) then re-run."; fi
info "Installing Python audio deps (numpy, soundfile, librosa)"
python3 -m pip install --quiet --upgrade --user numpy soundfile librosa \
  || python3 -m pip install --quiet --upgrade numpy soundfile librosa \
  || warn "pip install failed. Run manually: python3 -m pip install numpy soundfile librosa"
python3 -c "import numpy, soundfile, librosa" 2>/dev/null && ok "Python audio deps ready" || warn "Python audio deps not importable yet (sound pass will fail until fixed)."

# ---- 4. Prefetch HyperFrames so the first render isn't a surprise download ----
info "Fetching HyperFrames (via npx, cached for later)"
npx --yes hyperframes@latest --version >/dev/null 2>&1 && ok "HyperFrames ready" || warn "Could not prefetch HyperFrames; npx will fetch it on first render."

# ---- 5. Generate the sound kit (idempotent; sfx/ ships pre-built but this proves the toolchain) ----
if python3 -c "import numpy, soundfile" 2>/dev/null; then
  info "Generating the SFX kit into sfx/"
  python3 templates/make_kit.py >/dev/null 2>&1 && ok "SFX kit generated (25 sounds)" || warn "SFX generation failed; the pre-built sfx/ still works."
fi

echo
echo "${GREEN}${BOLD}Setup complete.${OFF}"
echo "Next: read ${BOLD}docs/HOW-IT-WORKS.md${OFF}, then follow ${BOLD}docs/TUTORIAL.md${OFF}."
echo "Or render the example right now:  ${BOLD}./scripts/render.sh example --sound${OFF}"
