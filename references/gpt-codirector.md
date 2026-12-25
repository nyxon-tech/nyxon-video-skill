# GPT as co-director

GPT has the stronger graphic eye; Claude has the brand rules, the text, the timing and the code. Use both on every
designed video: ask GPT before building, show it the result before rendering the final.

Needs the user's own signed-in Codex CLI (ChatGPT account). Each question uses their limit, so ask twice per video, not
ten times. No Codex: skip this step, say so, and review the sheet yourself against [craft.md](craft.md).

## Who does what

| Job | Who |
|---|---|
| Idea, look, composition, storyboard, critique | GPT proposes, Claude decides |
| Characters, props, start frames | ChatGPT images through the `image-craft` skill |
| Motion of a still picture | an image-to-video tool, prompted with GPT (below), or code |
| On-screen text (Persian above all), logo, price, captions, sound, cut, export | Claude: HyperFrames or ChatCut |
| Truth: prices, claims, rights, consent | Claude, then the user |

ChatGPT itself does not generate video: OpenAI closed Sora in 2026 (app 26 April, API 24 September). Check again before
telling a user otherwise.

## Round 1 · before building

```bash
node $SKILL/scripts/gpt.mjs ask direction.md --image reference.jpg --out direction.answer.md
```

`direction.md`, short and concrete:

```markdown
You are the art director. Reel, 1080x1920, 12 s, Persian, for <what the brand sells, one line>.
Viewer: <one situation>. They must do: <one action>.
Fixed: palette <hex>, font Vazirmatn, characters in the attached image, text safe area x 60-940 y 230-1500.
Not allowed: <claims, topics>.
Give three ideas that differ in mechanism. For the best one: a shot table (seconds, picture, movement, text of at most
5 words a line, sound), the first frame described exactly, and how each cut is motivated by an object.
We build it in HTML/GSAP with cut-out characters: propose only what that can do.
```

## Round 2 · on a contact sheet, before the final render

```markdown
Attached: one frame per half second, left to right. Goal and limits as above.
Name the three things that hurt this most, worst first. For each: the time, what a viewer sees, the exact change
(position, size, seconds). Then say what must not be touched.
```

## Judge the answer

It is advice. Take what makes the message clearer in the first second or the movement better motivated. Reject what
shrinks phone text, breaks a safe area or brand rule, adds a claim, or needs footage nobody has. Tell the user in one
line what you took and what you refused. Numbers it states about the picture can be wrong: check them on the frame.

## Image-to-video prompts

One start frame, one camera move, one action, 5 seconds. Structure:

```text
Animate the attached image. Keep the character's design, colours, proportions and background exactly as they are.
ACTION: one thing happens (0-5 s), with its start and its end pose.
CAMERA: locked, or one slow move.
AMBIENT: small things: dust, light, cloth.
END: settle and hold the last second.
AVOID: new objects, text, letters, logos, extra limbs, morphing, cuts, camera shake.
```

- The frame carries the look; the prompt only describes change.
- Generate 9:16 frames without text and leave the headline area calm. Add text, logo and price in the edit.
- For two shots that must join, use the last frame of the first as the start of the second.
- Two or three takes per shot. Reject drifting faces, melted hands, changed logos.
- Check the plan's commercial terms before an ad goes out; free tiers often forbid it or add a watermark.
- Clips then go through `ingest.py` and `edit.json` like any footage, or into ChatCut ([chatcut.md](chatcut.md)).

Never send GPT customer data, credentials, private documents or a real person's photo without their yes.
