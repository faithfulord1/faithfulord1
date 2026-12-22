# PALM92 AI Edit Studio
**Faith Wright · PALM92 Media · Editing for faith communities**

How can a viewer follow a testimony on a phone when the speaker and the photographs sit on opposite sides of the screen?

## Watch the original prototype

[![A sunrise over layered hills, with a line of prayer](poster.jpg)](Morning-Prayer.mp4)

[Open the 16-second video](Morning-Prayer.mp4) · [View the renderer](dawn.py)

*A morning prayer* demonstrates timed text, a steady reading area and a four-part musical phrase. It uses original graphics, synthesised notes and AI-assisted writing. No broadcast footage or voices are used in this demo.

## Editing lesson · Keep the evidence in the frame

For a separate practice project I used a 25-minute section of an NSPPD broadcast. I wanted the stories to encourage people while keeping the speakers’ words in context. Watch the original on the ministry’s channel at [the first testimony](https://www.youtube.com/watch?v=toHnMjqiqGk&t=5812s) or [the marriage testimony](https://www.youtube.com/watch?v=toHnMjqiqGk&t=5892s).

1. **Listen before cutting.** The second rough cut started halfway through a sentence. Starting at the speaker’s introduction gave her a complete opening without inventing words.
2. **Choose what stays visible.** A tight crop works for the speaker. When the wedding photographs appear, switch to the full picture. Restore the closer view afterwards.
3. **Give text a home.** In the first widescreen preview a title crossed the speaker’s face. Moving it onto the side panel kept the expression visible. In portrait, captions sit below the image.
4. **Check the export.** Listen at both ends, inspect scene changes and check the full file for decoding errors. A successful export cannot tell you whether the words are accurate.

| Private practice outputs | Landscape | Portrait | Approximate duration |
|---|---|---|---|
| First testimony | 1920 × 1080 | 720 × 1280 | 71 seconds |
| Marriage testimony | 1920 × 1080 | 720 × 1280 | 80 seconds |

Four files passed full audio and video decoding. Review included listening to the source audio and sampling rendered frames. Captions were timed manually. These are personal accounts. This independent portfolio documents editing decisions and does not imply endorsement by NSPPD or Streams of Joy.

## Reproduce the original demo

Run `python3 dawn.py` in a fresh folder with Python 3, Pillow, FFmpeg, Fontconfig, Lato and Playfair Display installed. The script writes Morning-Prayer.mp4 and preserves any existing file of that name. It demonstrates one composition. The editing service uses a separate human-reviewed workflow with ChatGPT, Python, FFmpeg and FFprobe.

Tutorial inspiration: [Shaba Studio’s code-driven editing walkthrough](https://www.youtube.com/watch?v=Jo7b-k-iMu0).
