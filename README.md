<p align="center">
  <img src="assets/banner.png" alt="voidbloom" width="100%">
</p>

<p align="center">
  <img alt="python" src="https://img.shields.io/badge/python-3.8%2B-7b5cf0?style=for-the-badge&logo=python&logoColor=f5e6ff&labelColor=0b0711">
  <img alt="license" src="https://img.shields.io/badge/license-MIT-c070f0?style=for-the-badge&labelColor=0b0711">
  <img alt="terminal" src="https://img.shields.io/badge/runs%20in-your%20terminal-e060f0?style=for-the-badge&labelColor=0b0711">
  <img alt="deps" src="https://img.shields.io/badge/deps-numpy%20%2B%20parec-9a4de0?style=for-the-badge&labelColor=0b0711">
</p>

<p align="center">
  <b>sixteen audio-reactive effects &nbsp;·&nbsp; one file &nbsp;·&nbsp; wears your terminal's own colors</b>
</p>

<p align="center">
  <img src="assets/demo.gif" alt="voidbloom cycling through every effect" width="720">
</p>

---

## ✦ What is this

**voidbloom** listens to whatever your system is playing and turns it into
particles, galaxies, storms and light in your terminal. No GUI, no GPU, no
config files. It is a single Python script that draws with half-block
characters for twice the vertical resolution, and it paints with **your
terminal's own ANSI palette**, so it automatically matches whatever theme you run.

- **Sixteen effects**, each reacting to bass, mids, treble and beats differently
- **Follows your theme**: uses palette slots, not hardcoded colors; empty cells keep your native background (and transparency)
- **Full screen, nothing else**: the status bar is hidden by default
- **Remembers you**: reopens on the last effect, color and gain you used
- **Tells you when something's wrong**: an on-screen notice if no audio arrives or capture dies
- **Beat-aware**: kicks fire shockwaves, lightning, bursts and flashes
- **One file, two dependencies**: `python3` + `numpy`, plus `parec` for capture
- **Fast**: only changed rows are redrawn, with run-length-encoded color spans

---

## ✦ The effects

<p align="center">
  <img src="assets/preview.png" alt="all sixteen effects" width="100%">
</p>

| key | effect | what it does |
|:---:|--------|--------------|
| `1` | **SPECTRE** | mirrored spectrum, lows meeting in the center, peak caps that hang then drop |
| `2` | **ECLIPSE** | a textured moon that swells on bass, with a spectrum ring and orbiting sparks |
| `3` | **CINDERS** | embers rising off the spectrum, burst on the kick, drifting in turbulence |
| `4` | **SLIPSTREAM** | hyperspace starfield; every kick punches the speed |
| `5` | **STORMFRONT** | rain and drifting clouds; strong beats throw lightning and flash the sky |
| `6` | **HALO** | a polar oscilloscope ring over an inner spectrum ring |
| `7` | **AURORA** | light curtains that rise on bass and flare on beats |
| `8` | **VORTEX** | a rotating spiral galaxy with a shockwave ring on every kick |
| `9` | **DATAFALL** | cyberpunk data rain, one stream per frequency band |
| `0` | **WORMHOLE** | a twisting tunnel; bass wobbles the rings, the spectrum bulges them |
| `⇧1` | **SPIRO** | spirograph curves that morph to a new pattern on strong beats |
| `⇧2` | **FIREWORKS** | every kick launches a shell; rings and spheres, treble adds glitter |
| `⇧3` | **SKYLINE** | a neon city; windows light up with the spectrum, antennas blink |
| `⇧4` | **RADAR** | a glowing sweep that leaves the spectrum behind as fading blips; kicks send a ping |
| `⇧5` | **WATERFALL** | a spectrogram pouring down from the top: newest sound first, lows in the middle |
| `⇧6` | **WARP** | TNG-style warp drive: engage on a big beat, stars streak, drop out on quiet (see below) |

(`⇧` is Shift, so `⇧1` is `!`, `⇧2` is `@` and so on, on a US keyboard layout. Any effect also works with `--mode <name>`; `voidbloom --list-modes` prints them all.)

### About WARP

Built to follow the TNG-era viewscreen rather than a generic "hyperspace" look. What I checked in
fan and production sources, and how WARP uses it:

- **Streaks radiate from the center of the screen.** The vanishing point is the middle of the view.
- **Stars are stationary until the ship engages**, and when it drops out the streaks collapse back into ordinary stationary stars. So WARP has real states: *all stop → engage → warp → drop out*.
- **Engaging is hidden behind a flash of light**, and the streaks get longer at higher warp.
- **The music drives it.** A strong beat after a lull engages; a quiet stretch (about 1.6 s) drops you out; loudness sets the warp factor, shown in the status line (`h`) as `all stop`, `impulse` or `warp 8.6` on a TNG-style scale that never reaches 10.
- **Colors.** TNG's streaks were short and rainbow-tinted. Try `voidbloom --mode warp --color trek` for a blue-to-white spectral ramp. It uses one ramp per effect, so it isn't a different hue on every streak; it follows your terminal theme by default.

Not included: the exterior "rubber-band" stretch of the Enterprise-D leaving the frame, since that is a shot of a ship and this is a starfield. I also didn't find a source describing Voyager's warp visuals separately from TNG, so WARP treats them as the same era.

<p align="center">
  <img src="assets/warp.png" alt="WARP going from all stop to engage, cruise, drop out" width="100%">
</p>

---

## ✦ Install

### Quick start

```bash
git clone https://github.com/SuicideFromVenus/voidbloom.git
cd voidbloom
./install.sh
voidbloom --demo        # no audio needed
voidbloom               # visualize what's playing
```

`install.sh` detects `dnf`, `pacman`, `apt` or `zypper`, installs what's missing,
and copies `voidbloom` to `~/.local/bin`. Run `./install.sh --no-deps` to skip
the package step, or `./install.sh --uninstall` to remove it.

### Requirements

| need | why | notes |
|------|-----|-------|
| **Python 3.8+** | runs the script | preinstalled on most distros (developed on 3.12) |
| **numpy** | FFT and the canvas math | `python3-numpy` / `python-numpy` |
| **`parec`** | captures the audio | ships in `pulseaudio-utils` / `libpulse`; works on **PipeWire** through `pipewire-pulse` |
| 256-color terminal | palette slots 0-15 | truecolor is only needed for the optional `moon` preset |

<details>
<summary><b>Fedora / Ultramarine / Nobara</b></summary>

```bash
sudo dnf install python3 python3-numpy pulseaudio-utils
install -Dm755 voidbloom ~/.local/bin/voidbloom
```
</details>

<details>
<summary><b>Arch / EndeavourOS / CachyOS / OrbitOS</b></summary>

```bash
sudo pacman -S --needed python python-numpy libpulse
install -Dm755 voidbloom ~/.local/bin/voidbloom
```
</details>

<details>
<summary><b>Debian / Ubuntu / Mint / Pop!_OS</b></summary>

```bash
sudo apt update && sudo apt install python3 python3-numpy pulseaudio-utils
install -Dm755 voidbloom ~/.local/bin/voidbloom
```
</details>

<details>
<summary><b>openSUSE</b></summary>

```bash
sudo zypper install python3 python3-numpy pulseaudio-utils
install -Dm755 voidbloom ~/.local/bin/voidbloom
```
</details>

<details>
<summary><b>Anything else / no root</b></summary>

```bash
python3 -m pip install --user numpy      # or use your distro's numpy package
# parec must come from your distro (libpulse / pulseaudio-utils)
install -Dm755 voidbloom ~/.local/bin/voidbloom
```
</details>

If `voidbloom` is "command not found", `~/.local/bin` is not on your `PATH`:

```bash
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc && source ~/.bashrc
```

### Update / uninstall

```bash
cd voidbloom && git pull && ./install.sh --no-deps     # update
./install.sh --uninstall                               # remove
```

---

## ✦ Usage

```bash
voidbloom                          # capture system audio, full screen
voidbloom --demo                   # built-in synthetic track
voidbloom --mode vortex            # start on a specific effect
voidbloom --mode halo --color moon --auto
voidbloom --status                 # start with the status line visible
voidbloom --shuffle                # auto-cycle effects in random order
voidbloom --fade                   # blend the dimmest pixels into your background
voidbloom --no-state               # ignore / don't write the remembered settings
voidbloom --list-modes             # print every effect and its key
voidbloom --fps 30                 # lighter on very large terminals
voidbloom --list-sources           # find an audio source name
voidbloom --source <name>          # capture a specific source
voidbloom --ramp 4,12,5,13,1,9,15  # your own palette slots, dark -> hot
```

### Keys

The screen is **100% visualizer** by default. Press `h` anytime to bring up the key hints.
Your last effect, color preset, gain and fade setting are remembered in
`~/.local/state/voidbloom/state.json` (use `--no-state` to skip).

| key | action |
|:---:|--------|
| `space` / `→` | next effect |
| `←` | previous effect |
| `1` – `9`, `0` | jump to effects 1–10 |
| `⇧1` – `⇧6` | jump to effects 11–16 |
| `c` | cycle color preset |
| `a` | auto-cycle: off → in order → shuffle |
| `f` | faint fade: dimmest pixels blend toward your real background |
| `+` / `-` | sensitivity |
| `h` or `?` | show / hide the status line (it takes one row while visible) |
| `q` | quit |

---

## ✦ Colors

By default voidbloom uses **ANSI palette slots**, not RGB, so it reads your terminal theme
and leaves empty cells on your terminal's native background.

| preset | type | ramp (dark → hot) |
|--------|------|-------------------|
| `palette` *(default)* | your theme | slots 4, 12, 5, 13, 1, 9, 7, 15 |
| `moon` | truecolor | fixed violet → orchid → white gradient |
| `trek` | truecolor | dark blue → blue → cyan → white (made for WARP) |
| `ember` | your theme | slots 1, 9, 3, 11, 7, 15 |
| `ice` | your theme | slots 4, 12, 6, 14, 7, 15 |
| `mono` | your theme | slots 8, 7, 15 |

The default ramp is ordered for a violet theme (indigo → violet → orchid → white). On other themes,
reorder it with `--ramp`, for example `--ramp 4,12,6,14,15` for a cool blue-to-white sweep.
The screenshots here use a violet theme; in your terminal the colors come from yours.

---

## ✦ How it works

```
 system audio ──parec──▶ ring buffer ──▶ 2048-pt FFT (Hann)
                                            │
              128 log-spaced bands ◀────────┤  auto-gain, attack/release smoothing
              bass / mid / treble  ◀────────┤  beat detection on bass flux
                                            ▼
        effect draws into a float canvas (2 sub-pixels per cell, with trail fade)
                                            ▼
     quantize to palette levels ─▶ ▀ half-blocks ─▶ row diff + run-length ANSI
```

Every effect is a small class with a `draw(canvas, analyzer, dt, t)` method, so adding one is about
thirty lines. Copy a simple one (`Halo` is a good start), add it to the `MODES` list, and it gets a key.
An effect can also define `info()` to put a short readout in the status line (WARP uses it for the warp factor).

---

## ✦ Troubleshooting

<details>
<summary><b>The bars are flat, or nothing reacts</b></summary>

Check that audio is playing and that capture works:

```bash
timeout 2 parec -d @DEFAULT_MONITOR@ --format=s16le | wc -c      # should be a big number
voidbloom --list-sources                                         # look for a *.monitor source
voidbloom --source <that-monitor-name>
```
Press `+` to raise the gain. Without `parec`, voidbloom exits and suggests `--demo`.
</details>

<details>
<summary><b>"no audio signal" appears on screen</b></summary>

voidbloom shows this when the capture source has been silent for six seconds, and
"audio capture stopped" if `parec` exits. Play something, then run `voidbloom --list-sources`
and pass the right monitor with `--source`.
</details>

<details>
<summary><b>It only shows the demo track</b></summary>

`--demo` is the only thing that selects it. Check for a shell alias or launcher adding the flag:
`type -a voidbloom` and `alias | grep voidbloom`. With the status line on (`h`) the source is shown.
</details>

<details>
<summary><b>The colors look wrong</b></summary>

voidbloom uses your terminal's palette slots, so unusual themes can produce an unexpected sweep.
Pick a preset with `c`, or set slots yourself: `--ramp 4,12,5,13,1,9,15`. For a fixed look that ignores
your theme, use `--color moon` (needs a truecolor terminal).
</details>

<details>
<summary><b>It stutters on a huge terminal</b></summary>

Lower the frame rate: `voidbloom --fps 30`. Cost scales with window size.
</details>

<details>
<summary><b>Regenerating the screenshots</b></summary>

`python3 tools/make_previews.py` re-renders `assets/banner.png`, `assets/preview.png`, `assets/warp.png`
and `assets/demo.gif` headlessly from the built-in demo track (needs numpy and Pillow).
</details>

---

## ✦ License

[MIT](LICENSE). Do what you like with it.

<p align="center"><sub>made for dark terminals · let it bloom</sub></p>
