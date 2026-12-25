# Ad videos

For a reel, story or in-chat ad that should make someone do one thing. Look and rules come from the brand kit; this is
the shape. Consult GPT first ([gpt-codirector.md](gpt-codirector.md)).

## Shape

| Time | Job | Test |
|---|---|---|
| 0.0 s | the viewer's problem as an object, headline already readable | mute it, look at frame 0 for one second |
| 0-3 s | the problem moves | is it their situation, or our slogan? |
| 3-7 s | the same object changes: what we do | could a rival say this sentence? |
| 7-10 s | proof: live price, how it is delivered, a trial | is it true today? |
| last 3 s | one action and one address, nothing moving | can it be read from an arm's length? |

6 to 15 seconds, 3 or 4 scenes. One idea and one action. If two things must be said, make two ads.

## Craft

- Headline at most 5 words a line, 2 lines; at least 84 px on a 1080 frame. Support line at least 44 px.
- The character enters differently each scene and does something with the object. Bobbing in place is not acting.
- Cuts are pulled by something in the picture: a curtain, a passing vehicle, a thrown card.
- Price comes from the live source at render time, with its unit; never typed into the composition.
- Urgency only when real, with its end time. No invented reviews, counters, "last chance" or crossed-out prices.
- No absolute claims ("fastest", "never disconnects", "100% safe", guaranteed income).
- Sound helps but the ad works muted. Social master -14 LUFS (`master_social.sh`).

## Sizes

| Place | Frame | File |
|---|---|---|
| Instagram reel | 1080x1920, text in x 60-940, y 230-1500 | H.264, AAC, -14 LUFS |
| Telegram story by a person | 1080x1920 | H.264 |
| Telegram story by a bot (`postStory`) | 720x1280, up to 60 s, under 30 MB | H.265, MP4, a key frame every second, streamable |
| Video in a Telegram message with text | 1280x1280 or 1280x720 | H.264; a tall video narrows the bubble and squeezes the text under it |

```bash
ffmpeg -i reel.mp4 -vf scale=720:1280 -c:v libx265 -tag:v hvc1 -crf 26 -g 30 -keyint_min 30 -c:a aac -b:a 128k -movflags +faststart story.mp4   # 30 fps source
```

## Deliver

The video, a cover frame, the caption, the tracked link name, and one line on what to measure (starts, buyers, income),
not views. Keep the scene file: a new price or headline is a re-render, not a new project.
