# HANDOFF archive: Repost Tool

Moved here from HANDOFF-repost-tool.md on 2026-10-13 (session 3). Never delete.

## Spec (section 7, as of session 2)

### Inputs and options
- **Video** (drag and drop). Auto-detect shape:
  - **Landscape** → full treatment: crop, zoom, place in the frame, hook and credit above, captions below.
  - **Portrait / already 9:16** → keep the framing (scale to fit 1080×1920), only add music, captions and hook if asked. Put hook text on a semi-transparent band so it stays readable over the video.
- **"Source has burned-in subtitles"** toggle (default ON for Dreamina clips; changed to default OFF, see Decisions): crop out the bottom subtitle band. In the tests, subtitles sat at about 88–94% of the frame height, so keep the crop above ~86%.
- **Output size:** 9:16 (1080×1920), 4:5 (1080×1350), 1:1 (1080×1080), 16:9 (1920×1080). Zoom slider for how big the video sits in the frame (default about 1.25–1.5× of the full-width fit).
- **Hook:** 2 lines. Line 1 white, line 2 gold `#FFC84D`. Empty = no hook.
- **Credit line:** e.g. "Inspired by Pulp Fiction (1994)". Empty = none.
- **Captions:** on/off, size slider, editable list after transcription.
- **Background:** black, or blurred (a scaled-to-cover copy of the video, `boxblur=20`, darkened about 40%).
- **Music** (optional MP3/WAV/M4A): volume, start point in the song (seconds), fade-in and fade-out lengths, mode = **duck under dialogue** or **replace audio**. Loop the music if it's shorter than the video.
- **Presets:** save/load all settings as JSON (e.g. "Noir series").

### Layout for 9:16 (proven)
| Element | Spec |
|---|---|
| Canvas | 1080×1920, black |
| Hook | Inter Display Black 78–82px, centered, center y≈320–340, max 3 lines |
| Credit | Inter Display Medium 34–38px, grey `#A0A0A0`, center y=500 |
| Video | top y≈560–570, width 1080, height 675–705 |
| Captions | Inter Display ExtraBold 66px, white, 5px black outline, top y≈1290–1300, side margins 70px. Stays clear of TikTok's bottom and right-side UI |
For other sizes, scale these positions proportionally.

### FFmpeg recipe (proven)
1708×960 Dreamina source with burned subtitles:
```
[0:v]crop=1280:800:214:25,scale=1080:675:flags=lanczos,unsharp=5:5:0.4,setsar=1[v];
color=c=black:s=1080x1920:r=24[bg];
[bg][v]overlay=0:560:shortest=1,ass=subs.ass:fontsdir=fonts,format=yuv420p[out]
```
1024×576 source: `crop=720:470:152:15,scale=1080:705`, overlay at y=570.
General rule: crop width ≈ 75% of the source width (centered), crop height = from about 3% of the top down to just above the subtitle band.

Music, duck mode:
```
[0:a]aresample=48000,asplit=2[dlg][key];
[1:a]aresample=48000,atrim=0:<dur>,volume=-12dB,afade=t=in:d=0.8,afade=t=out:st=<dur-2.5>:d=2.5[mus];
[mus][key]sidechaincompress=threshold=0.03:ratio=5:attack=30:release=500[duck];
[dlg][duck]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[aout]
```
Start point: `-ss <start>` on the music input. Loop: `-stream_loop -1` on the music input + atrim.
Reference levels: dialogue about −14 LUFS, music tracks −12 to −15 LUFS. −12 dB plus ducking sat well under the dialogue.

Export: `-c:v libx264 -preset slow -crf 17 -profile:v high -maxrate 12M -bufsize 24M -c:a aac -b:a 192k -ar 48000 -movflags +faststart`

### ASS styles (proven)
```
Style: Hook,Inter Display Black,78,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,5,60,60,0,1
Style: Credit,Inter Display Medium,34,&H00A0A0A0,&H00A0A0A0,&H00000000,&H00000000,0,0,0,0,100,100,1,0,1,0,0,5,60,60,0,1
Style: Sub,Inter Display ExtraBold,66,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,0,0,1,5,0,8,70,70,1290,1
```
Hook event: `{\pos(540,340)}Line one\N{\c&H4DC8FF&}Line two` (ASS colors are BGR, so `&H4DC8FF&` = #FFC84D). PlayResX 1080, PlayResY 1920.

### Captions (faster-whisper)
- Model `small` (or `base.en` for speed) on CPU, int8. It downloads once and then works offline.
- Use word timestamps and group words into lines of ≤ ~32 characters and ≤ ~2.5s, splitting at punctuation and pauses.
- No overlapping cues (clamp ends). Show the result in an editable list before export.

### GUI
- **Gradio** (confirmed). One screen: drop zones (video, music) → settings → **Preview frame** (renders one still) → **Export**.

### Windows setup
- Python 3.11+ from python.org (tick "Add to PATH").
- FFmpeg: `winget install Gyan.FFmpeg`
- `pip install -r requirements.txt` (faster-whisper, gradio, …)
- `run.bat` launches the app.
