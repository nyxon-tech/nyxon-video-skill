# iPhone HDR (HLG / Dolby Vision) → SDR — getting the light right

iPhones record HDR by default. Imported as-is, editors and browsers tone-map them badly: faces burn, whites clip
(~34 % vs ~12 %), and HDR clips look a stop brighter than SDR clips next to them. **Convert every HDR clip to an
SDR copy before editing; keep the original untouched.**

## Detect

```bash
ffprobe -v error -select_streams v:0 -show_entries stream=color_transfer,color_primaries,width,height -of compact clip.MOV
```
`color_transfer=arib-std-b67` = HLG, `smpte2084` = PQ/HDR10. Dolby Vision clips also carry DOVI side data.

## Convert (three recipes, best first)

1. **Phone look (Dolby-Vision-aware), preferred when ffmpeg has libplacebo + Vulkan:**
   `bash $SKILL/scripts/reel-kit/to_phone.sh <outdir> <prefix> clip1.MOV clip2.MOV`
   (`libplacebo=tonemapping=bt.2390:colorspace=bt709…`). The user rejected flatter, lifted grades: "به حالت عادی
   برگردون" — the phone's own look is the target.
2. **Hable with per-clip npl:** pick values on a comparison grid, then convert:
   ```bash
   bash $SKILL/scripts/reel-kit/grade_test.sh grid.jpg 3.0 clip1.MOV clip2.MOV     # columns npl 203 / 260 / 320
   bash $SKILL/scripts/reel-kit/to_sdr.sh <outdir> <prefix> clip1.MOV:260:1.06 clip2.MOV:300:1.08
   ```
   npl 240–260 neutral, 280–300 bright/blown scenes, contrast 1.06–1.08. Higher npl = darker.
3. **Mobius (the first talking-head episodes):**
   ```bash
   ffmpeg -i in.MOV -vf "zscale=primariesin=bt2020:transferin=arib-std-b67:matrixin=bt2020nc:rangein=limited:transfer=linear:npl=500,format=gbrpf32le,zscale=primaries=bt709,tonemap=tonemap=mobius:param=0.3:desat=2,zscale=transfer=bt709:matrix=bt709:range=limited,format=yuv420p" \
     -c:v libx264 -crf 15 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -fps_mode passthrough -c:a copy out-sdr500.mp4
   ```
   npl 300 looked right for one batch of clips, **500 for most iPhone faces**, and a clip under strong overhead
   light needed npl 900 plus highlight curves `curves=all='0/0 0.55/0.55 0.8/0.74 1/0.88',eq=saturation=1.06`.
   (`reel-kit/env.sh` exposes it as `tonemap_mobius_vf <npl> [extra filters]`.)

## Choose by measuring, not guessing

- Render npl candidates side by side at the same timestamp; compare mean luma and % clipped skin against a reference
  (the phone's own SDR export if the user has one). npl depends on the footage — it was 300 on one shoot and 500
  on the next.
- **Tag check:** the output must report `color_transfer=bt709`. ffmpeg 9 kept the HLG tag on a tone-mapped file
  once, and ChatCut brightened it a second time in viewer AND export ("چرا نور رو انقد زیاد کردی"). The reel-kit
  scripts force the tag with `-bsf:v h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1`.
- After placing in the editor, compare a viewer frame's brightness with the local file — they must match.
- Name outputs in ASCII (`gym3-sdr.mp4`, `3-sdr500.mp4`): some editors rename non-ASCII files.

## Other footage problems seen

- **Low-res source (256×480):** a messenger re-encode — upscale (lanczos + light unsharp) as a stopgap, tell the user
  it will look soft and ask for the original. When the original arrives, prove it is the same take
  (`reel-kit/sync_audio.py old new`, score ≈ 0.99) and add the measured offset (e.g. +0.100 s) to `sourceStart`.
- **One clip much wider than the rest:** zoom 1.25–1.9× so the face sits where it sits in the other clips.
- **Rotated iPhone clips** print `1920,` for width in ffprobe — parse digits only.
