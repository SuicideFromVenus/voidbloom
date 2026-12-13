# Changelog

## 0.2.2

**Changed**
- removed the "no audio signal" message, so silence no longer covers the effects
  (the notice for a stopped capture stays)

## 0.2.1

**Fixed**
- WATERFALL was upside down: it now falls from the top, with older sound moving down

**Refined**
- all effects: cleaner trail endings, continuous lines, a smoother spectrum
- less clutter: fewer cross-shaped glows, fewer particles, softer flashes and halos
- SPECTRE peak caps hang then drop; SKYLINE windows no longer flicker randomly
- RADAR has a solid fading sweep in place of the hatched disk; WARP keeps its center clear

## 0.2.0

**New effects (7):** WORMHOLE, SPIRO, FIREWORKS, SKYLINE, RADAR, WATERFALL and WARP
(a TNG-style warp drive with real states: all stop, engage, warp, drop out).

**New**
- `trek` color preset (truecolor blue-to-white), `f` faint-fade toggle and `--fade`
- `a` cycles auto-cycle off / in order / shuffle; `--shuffle`
- effects 11-16 on Shift+1..6; `0` jumps to effect 10; `--list-modes`
- remembers last effect, color, gain and fade in `~/.local/state/voidbloom/state.json` (`--no-state` to skip)
- on-screen notice when no audio arrives for 6 s or when capture (`parec`) stops
- per-effect status readout (`info()`), `--version`

**Fixed / changed**
- status line is hidden by default; hiding it gives the row back to the effect
- exits cleanly (terminal restored) on SIGTERM and SIGHUP
- no more f-string backslash that broke Python < 3.12
- removed the in-script `--png` renderer; use `tools/make_previews.py`

## 0.1.0
First release: nine effects, palette-slot colors, demo track.
