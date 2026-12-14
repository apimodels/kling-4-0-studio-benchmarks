# Kling 4.5 Preview Open Prompt & X Video Collection (553 Cases)

Curated, deduplicated dataset of **553 real Kling 4.5 Preview video cases** collected from X (Twitter) creators across English, Japanese, Chinese, and Korean — including **116 verbatim creator prompts**, **82 workflow breakdowns**, and **355 verified showcases**.

- **Interactive Searchable Gallery (GitHub Pages)**: https://apimodels.github.io/kling-4-0-studio-benchmarks/kling-4-5-prompts/
- **Full Multilingual Gallery (7 Locales on APIMODELS)**: https://apimodels.app/kling-4-5-prompts
- **Raw JSON Dataset (CC BY 4.0)**: [prompts.json](../docs/kling-4-5-prompts/prompts.json)
- **Chinese Index**: [README.zh-CN.md](./README.zh-CN.md)
- **Runnable Python API Starter**: [run_kling45_prompt.py](./run_kling45_prompt.py)

## API Pricing Summary (`kling-4.5-preview` on APIMODELS)

| Mode | Resolution | Price | 5s | 15s | 45s | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| Sample Mode (`std`) | 480p (848x480) | `$0.065/s` | `$0.325` | `$0.975` | `$2.925` | Rapid multi-cut & acting iteration |
| Final / 14-day `draft_task_id` Upgrade (`pro`) | 1080p (1888x1072) | `$0.25/s` | `$1.25` | `$3.75` | `$11.25` | Exact frame-lock upgrade from any 480p sample within 14 days |
| Failed / Rejected Task | Any | `$0.00` | `$0.00` | `$0.00` | `$0.00` | Automatic $0 billing on failures |

## Category Breakdown

| Category | Slug | Cases | On-Site Page |
| --- | --- | --- | --- |
| 45s Long-Form & Multi-Cut | `45s-long-form` | 98 | https://apimodels.app/kling-4-5-prompts/45s-long-form |
| Cinema, Action & VFX | `cinema-action-vfx` | 79 | https://apimodels.app/kling-4-5-prompts/cinema-action-vfx |
| Anime, 2D & Stylized 3D | `anime-stylized` | 37 | https://apimodels.app/kling-4-5-prompts/anime-stylized |
| Dialogue, Audio & Short Drama | `dialogue-audio-drama` | 57 | https://apimodels.app/kling-4-5-prompts/dialogue-audio-drama |
| Commercial, Ads & Product | `commercial-product` | 69 | https://apimodels.app/kling-4-5-prompts/commercial-product |
| Image-to-Video & Keyframes | `i2v-first-last-frame` | 165 | https://apimodels.app/kling-4-5-prompts/i2v-first-last-frame |
| Comparisons & Benchmarks | `benchmarks-comparisons` | 48 | https://apimodels.app/kling-4-5-prompts/benchmarks-comparisons |

## All 116 Verbatim Creator Prompts (Top Ranked)

### K45-001 — GPT-6.3 Astra + Higgsfield Kling 4.5 is definitely my favorite workf
- **Creator**: [@axultan](https://x.com/axultan/status/2132538020817711615) · **Category**: `commercial-product` · **Duration**: `30.04s` · **Aspect**: `1:1` · **Likes**: `528`

```text
GPT-6.3 Astra + Higgsfield Kling 4.5 is definitely my favorite workflow for anime production

one simple prompt:

“Use Higgsfield plugin to draw a manga fight between a water mage and a light mage, then animate it with Kling”

the cheapest place to run Kling 4.5? @higgsfield
```

### K45-002 — There has never been a lip-sync model this good. The song lyrics are
- **Creator**: [@miilesus](https://x.com/miilesus/status/2131785424183996543) · **Category**: `i2v-first-last-frame` · **Duration**: `45.04s` · **Aspect**: `16:9` · **Likes**: `343`

```text
There has never been a lip-sync model this good. The song lyrics are included in the prompt  🎶

Image: Midjourney V9
Prompt: GPT Astra 6.3
Video: Kling 4.5 Preview
```

### K45-003 — Kling 4.5 preview (45s)
- **Creator**: [@IamEmily2050](https://x.com/IamEmily2050/status/2132223767879569417) · **Category**: `commercial-product` · **Duration**: `45.04s` · **Aspect**: `16:9` · **Likes**: `335`

```text
Kling 4.5 preview 
Really promising, looking forward to see what people will do with it.

{
  "meta": {
    "format": "Theatrical high-budget 2D Japanese anime film sequence",
    "duration_seconds": 45,
    "aspect_ratio": "16:9",
    "fps": 24,
    "visual_style": "Crisp hand-drawn 2D character animation with clean cel shading over rich painted 3D-perspective Japanese temple architecture and subtle 35mm film grain",
    "language": "Japanese"
  },
  "hero": {
    "hotaru": {
      "role": "Protagonist (original Japanese character)",
      "appearance": "18-year-old Japanese female shrine-blade apprentice with messy chin-length jet-black hair, sharp dark-amber eyes, a smudge of ash, and a thin cut across her cheekbone",
      "initial_state": "Torn dark-indigo linen haori and mud-stained white battle hakama, clutching the snapped cedar shaft of a broken naginata",
      "transformed_state_after_15s": "Sleek, solid white-lacquered and brushed-gold Japanese samurai shoulder and chest armor plates (sode and do) over her indigo tunic, a long crimson-and-white cloth sash snapping in the wind, wielding a single slender forged-steel naginata coiled with tight ribbons of white wind and pale-gold sparks"
    },
    "kurogane": {
      "role": "Antagonist (original Japanese character)",
      "appearance": "Towering, gaunt Japanese armored demon-general in charred black lacquered o-yoroi armor and a frayed dark-crimson jinbaori, face hidden behind a cracked black-iron Noh-inspired demon mask with a single dim vertical violet eye-slit",
      "stance_and_weapon": "Grounded on the stone courtyard, wielding a massive curved black-steel nodachi trailing dark violet smoke and faint embers"
    }
  },
  "world": {
    "location": "Vast ruined mountain-top Japanese shrine courtyard at night during a dry gale, featuring weathered cedar pillars, a fractured vermilion torii gate, cracked wet flagstones covered in grey ash and fallen leaves, surrounded by dark cedar silhouettes under a deep indigo night sky",
    "lighting_arc": "Starts dim and cold under slate-blue moonlight with faint violet embers along Kurogane's nodachi; when Hotaru transforms, warm pale-gold light from her wind-sparks illuminates the vermilion torii gate and swirling ash from below, creating strong warm-against-cold contrast while keeping the night sky unchanged"
  },
  "shots": [
    {
      "time": "0-5s",
      "scale": "Vast wide shot",
      "framing_and_motion": "Viewed from beneath the fractured vermilion torii gate; slow, steady push-in",
      "action": "The ruined shrine courtyard lies in cold blue moonlight and drifting ash. Hotaru kneels small on the cracked flagstones on the left, clutching her snapped wooden shaft. Across the open courtyard, the tall armored Kurogane walks slowly toward her, dragging his smoking black nodachi across the stone and scraping a thin trail of violet sparks."
    },
    {
      "time": "5-10s",
      "scale": "Extreme close-up",
      "framing_and_motion": "On Hotaru's face, very shallow depth of field, almost no camera movement",
      "action": "Wind whips strands of jet-black hair across her bruised cheek and dark-amber eyes. She looks up steadily, catches her breath, and speaks with quiet resolve in Japanese: 「……もう、誰にも奪わせない。」 A pale-gold spark reflects in her eyes."
    },
    {
      "time": "10-15s",
      "scale": "Low-angle medium shot",
      "framing_and_motion": "From behind Hotaru's waraji boots, tilting steadily upward to frame her rising figure",
      "action": "She plants both feet firmly into the ash and stands upright. Grey ash and torn white paper talismans pull violently inward around her; a tight pillar of white wind and pale-gold lightning climbs her silhouette as solid white-lacquered and gold samurai armor plates lock cleanly over her shoulders and chest."
    },
    {
      "time": "15-20s",
      "scale": "Frontal medium-wide shot",
      "framing_and_motion": "Slow, steady push-in",
      "action": "The white wind pillar bursts outward in a clean horizontal ring, sweeping ash and leaves across the courtyard. Hotaru stands fully transformed in white-and-gold lacquer armor, her long crimson-and-white sash snapping violently in the gale, holding her slender forged-steel naginata coiled with white wind and pale-gold sparks as she lowers the blade toward Kurogane."
    },
    {
      "time": "20-25s",
      "scale": "Wide low-angle lateral tracking shot",
      "framing_and_motion": "Fast lateral tracking along the courtyard floor",
      "action": "Hotaru kicks off the wet stone and sprints low and fast across the courtyard, leaving a trail of kicked-up ash and gold sparks. Kurogane brings his massive black nodachi down in a heavy vertical cleave; Hotaru intercepts the blade head-on with her naginata, locking steel against steel in a sharp burst of gold and violet sparks."
    },
    {
      "time": "25-30s",
      "scale": "Tight over-the-shoulder close-up",
      "framing_and_motion": "Intense gold-and-violet cross-lighting, steady tight push-in toward Hotaru's amber eyes",
      "action": "The locked blades tremble inches from their faces while wind-blown sparks streak across the soft-focus foreground. Hotaru grits her teeth, shifts her back foot, and shouts one fierce Japanese battle cry: 「断ち切れ！！」"
    },
    {
      "time": "30-36s",
      "scale": "High-angle rising crane shot",
      "framing_and_motion": "Rising above the shattered torii gate in slow motion",
      "action": "Hotaru drives forward in one unbroken physical lunge, her naginata wrapped in a sculptural spiral of white wind and pale-gold sparks. Her thrust physically shatters Kurogane's black nodachi into flying steel shards and carries her body cleanly past his shoulder across the courtyard, carving a glowing wake through the swirling ash."
    },
    {
      "time": "36-41s",
      "scale": "Wide low-angle shot",
      "framing_and_motion": "Normal speed, slow dolly backward across the ruined flagstones",
      "action": "Hotaru skids to a controlled stop on one knee in the foreground, naginata angled down, crimson-and-white sash settling. In the soft-focus background, Kurogane's cracked black armor breaks apart quietly into rising grey ash and fading violet embers drifting toward the night sky."
    },
    {
      "time": "41-45s",
      "scale": "Locked-off intimate close-up",
      "framing_and_motion": "Completely static camera on Hotaru's face until the final frame",
      "action": "The gale dies to a gentle mountain breeze and the pale-gold sparks fade back to quiet blue moonlight. Ash drifts slowly down through the air; she exhales a quiet breath, eyes tired and calm."
    }
  ],
  "camera": {
    "movement_style": "Deliberate, weighty theatrical camera work: slow push-ins, one low tracking sprint, one rising crane shot, and a locked final shot",
    "scale_rhythm": "Every cut alternates scale between vast wide, human medium, and extreme close-up",
    "slow_motion_window": "30-36s only; natural motion speed everywhere else",
    "forbidden_moves": [
      "No erratic handheld shake",
      "No 360-degree orbits",
      "No crash zooms"
    ]
  },
  "audio": {
    "voice_language": "Native Japanese seiyuu voice acting",
    "timeline": [
      {
        "time": "0-10s",
        "music_and_sfx": "Howling mountain wind through cedar trees, distant low temple bell, heavy iron blade scraping flagstones, quiet breathing",
        "dialogue": [
          {
            "at": "2s",
            "speaker": "Kurogane (deep, raspy male Japanese voice)",
            "line": "「その程度で、何を守れる。」"
          },
          {
            "at": "6s",
            "speaker": "Hotaru (trembling yet resolute young female Japanese voice)",
            "line": "「……もう、誰にも奪わせない。」"
          }
        ]
      },
      {
        "time": "10-15s",
        "music_and_sfx": "Deep taiko drum pulse and sharp shakuhachi flute enter as the wind vortex builds"
      },
      {
        "time": "15-20s",
        "music_and_sfx": "Fast Tsugaru shamisen riff, full Japanese orchestral strings, and crisp rock percussion swell cleanly on the armor reveal"
      },
      {
        "time": "20-30s",
        "music_and_sfx": "Driving shamisen-and-orchestra Japanese anime battle score with ringing steel clangs and rushing wind",
        "dialogue": [
          {
            "at": "27s",
            "speaker": "Hotaru (raw, fierce Japanese battle cry)",
            "line": "「断ち切れ！！」"
          }
        ]
      },
      {
        "time": "30-36s",
        "music_and_sfx": "Brief 0.3-second complete silence right on impact at 30s, followed by shattering black steel and a soaring full-orchestra and taiko climax"
      },
      {
        "time": "36-45s",
        "music_and_sfx": "Drums and shamisen cut out completely, leaving a single melancholic koto pluck, faint wind chimes, dying mountain wind, and quiet breathing"
      }
    ]
  },
  "constraints": [
    "Both characters, their armor, and their weapons are completely original and must not resemble any existing anime, film, or game character.",
    "Keep Hotaru's chin-length jet-black hair, matte white-and-gold lacquer samurai armor, crimson-and-white sash, and slender steel naginata consistent in every shot after 15s.",
    "Both fighters remain grounded on the stone courtyard; the climax at 30-36s is a physical naginata lunge, not a stationary energy beam.",
    "No readable text, subtitles, logos, or watermarks anywhere.",
    "No morphing faces, no extra fingers, no warped hands, no duplicated figures."
  ]
}
```

### K45-004 — got early access to Kling 4.5 Preview and guys... this is pretty ins
- **Creator**: [@techhalla](https://x.com/techhalla/status/2131699904825184617) · **Category**: `dialogue-audio-drama` · **Duration**: `38.06s` · **Aspect**: `16:9` · **Likes**: `320`

```text
got early access to Kling 4.5 Preview and guys... this is pretty insane!

· sharp prompt adherence & cinematic storytelling
· fluid motion, camera control & natural acting
· up to 45s per generation
· 480p drafts, 1080p finals

The king is back

 #KlingAI45Preview #KlingAICPP
```

### K45-005 — First test using Kling 4.5 preview (45s)
- **Creator**: [@OrctonAI](https://x.com/OrctonAI/status/2131341408787116173) · **Category**: `45s-long-form` · **Duration**: `45.04s` · **Aspect**: `16:9` · **Likes**: `290`

```text
First test using  Kling 4.5 preview.
This is genuinly my first test.
This is a 1080p -  first frame - 45 second gen
I am very, very impressed. 
Been a while since i ran a 45s and it made me smile.

Kling are SO BACK!
#KlingAI45Preview  #KlingAICPP @Kling_ai
```

### K45-006 — And here is another Kling 4.5 preview video, hope you like it You ca
- **Creator**: [@Alin_Reaper05](https://x.com/Alin_Reaper05/status/2131407100454768841) · **Category**: `45s-long-form` · **Duration**: `45.04s` · **Aspect**: `16:9` · **Likes**: `240`

```text
And here is another Kling 4.5 preview video, hope you like it 😁You can find the prompt below 😉
```

### K45-007 — [JA] Kling 4.5 Preview VS HappyWan
- **Creator**: [@wtry1102](https://x.com/wtry1102/status/2132395163838541876) · **Category**: `i2v-first-last-frame` · **Duration**: `60.0s` · **Aspect**: `3:4` · **Likes**: `204`

```text
Kling 4.5 Preview VS HappyWan
こはるとすず「交換条件」

日常の何気ない会話のワンシーンを
二つの最新動画生成モデルで同じ脚本で作り比べ。

上のKling 4.5は、線の質感やタッチ、目元のニュアンスもNiji8で作った参照画そのまま。
下のHappyWanは、雪の日の柔らかい光、二人の表情を拾うカット割り、すずが照れるまでの間がもう商業アニメのワンシーンみたい。
もうこのレベルになるとプロンプト作り込めば
レイアウト等の極端な破綻はしないですね。
Kling4.5は肉まんの分ける部分、
HappyWanは二人が立ち止まった後の
こはるの移動方向でちょっと怪しい部分ありますが・・・

ちなみにどちらも生成ミスがありそこをAstraで（Kling4.5は音声、HappyWanは背景）の部分修正かけてます。正直そっちのほうが驚いてる・・・
```

### K45-008 — Kling 4.5 Preview really said "casual flex." (45s)
- **Creator**: [@YaseenK7212](https://x.com/YaseenK7212/status/2132511396319404219) · **Category**: `commercial-product` · **Duration**: `45.1s` · **Aspect**: `16:9` · **Likes**: `204`

```text
Kling 4.5 Preview really said "casual flex."

Just look at this camera work. The paper plane takes us flying through one gorgeous location after another, and the whole thing feels like one seamless animated adventure.

45 seconds of pure visual magic. I could watch this on repeat.
```

### K45-009 — The Little Cat Who Saved a Baby, created with Kling 4.5 Preview
- **Creator**: [@HeyZoyaKhan](https://x.com/HeyZoyaKhan/status/2131389333542449289) · **Category**: `commercial-product` · **Duration**: `45.04s` · **Aspect**: `16:9` · **Likes**: `187`

```text
The Little Cat Who Saved a Baby, created with Kling 4.5 Preview

I got early access to Kling 4.5 Preview, and I've been testing it.

From realistic character acting to dynamic movements and continuous one-take scenes, the results are interesting.

It supports up to 45 seconds of full-spec video generation with no frame drops, richer cinematic language, and greater control over action, emotion, and camera movement.

You can even start with a single-sentence prompt instead of building complicated instructions.

This explore different possibilities, from emotional storytelling to dynamic character-driven action.

If Kling 4.5 Preview is already this impressive, I can’t even imagine how good the full Kling 4.5 will be

For more updates check here @Kling_ai
```

### K45-010 — Kling 4.5 Preview (45s)
- **Creator**: [@GlitterPixely](https://x.com/GlitterPixely/status/2132308542375837805) · **Category**: `45s-long-form` · **Duration**: `45.04s` · **Aspect**: `9:16` · **Likes**: `168`

```text
Kling 4.5 Preview. 
Just throwing things at it 😆

Prompt in comments.
```

### K45-011 — One of my first tries with Kling 4.5 Preview (Early access)
- **Creator**: [@umesh_ai](https://x.com/umesh_ai/status/2131292990962549182) · **Category**: `dialogue-audio-drama` · **Duration**: `15.04s` · **Aspect**: `16:9` · **Likes**: `165`

```text
One of my first tries with Kling 4.5 Preview (Early access)

Up to 45s in a single generation, Draft Mode, better prompt adherence, character performances!

Kling 4.5 flagship model is coming soon!

@Kling_ai  

#KlingAI45Preview #KlingAICPP

Prompt : 15-second poetic experiment in a bare courtyard. A child approaches a tiny sapling with pruning scissors. Its shadow is impossibly large: a mature tree filled with moving bird silhouettes.  0–5s: The child raises the scissors toward one small branch. 5–10s: Before the blades close, the corresponding shadow branch falls away. Its birds scatter across the wall. The child freezes. 10–15s: The child lowers the scissors and waters the sapling. The missing shadow branch grows back. One bird lifts off the wall as a real bird and lands on the tiny tree.  Locked composition, clear sunlight, precise shadow animation. No text
```

### K45-012 — My first test with Kling 4.5 preview (45s)
- **Creator**: [@IamEmily2050](https://x.com/IamEmily2050/status/2131397988937506943) · **Category**: `commercial-product` · **Duration**: `45.04s` · **Aspect**: `16:9` · **Likes**: `165`

```text
My first test with Kling 4.5 preview.

{
  "pacing": "45s unbroken single take; slow quiet tension, micro-hesitation, sudden raw rupture, ice-cold finish.",
  "visual_physics": {
    "medium": "35mm naturalistic cinema film, fine grain",
    "color": "warm-lifted milky blacks, airy highlights, restrained nocturnal palette",
    "lighting": "low amber floor lamp behind them mixing with cool rain-streaked Tokyo skyline light through tall hallway glass"
  },
  "environment": {
    "location": "dim Tokyo high-rise apartment hallway at 1:30 AM",
    "layout": "wooden dining chair screen-left by rain-streaked glass; dark foyer entrance screen-right; narrow hardwood corridor between them"
  },
  "characters": {
    "woman": {
      "appearance": "Japanese woman, 31, narrow angular jawline, dark tired almond eyes with faint under-eye shadows, unretouched matte skin with natural pores, dark shoulder-length straight hair tucked behind her right ear with two loose strands brushing her cheek",
      "wardrobe": "oversized dark charcoal ribbed cashmere sweater with slightly pushed-up sleeves, loose black wool trousers, barefoot",
      "posture_and_tells": "seated sideways on the wooden chair in half-shadow, spine straight, hands resting calmly on her thighs, watching him with eerie unblinking stillness"
    },
    "man": {
      "appearance": "Japanese man, 33, lean build, slightly damp short black hair falling across his forehead, light jaw stubble, dark expressive eyes, tired lines at the corners",
      "wardrobe": "rumpled white cotton dress shirt with top two buttons undone and collar slightly damp from rain, dark charcoal trousers, heavy navy wool overcoat draped over his left forearm",
      "posture_and_tells": "relaxed shoulders entering from the foyer, fingers casually unbuttoning his right cuff; eyes flick involuntarily left for half a beat when lying"
    }
  },
  "camera_direction": {
    "lens_and_rig": "40mm prime on handheld-stabilized dolly, eye-level height, shallow depth of field",
    "opening_frame": "medium two-shot across the dim hallway—woman seated in sharp profile screen-left, man stepping from dark foyer screen-right",
    "movement_by_beat": [
      { "window": "0-8s", "move": "slow, almost imperceptible forward dolly glide toward the center of the corridor as he freezes mid-step" },
      { "window": "8-17s", "move": "smooth push-in narrowing onto a tighter over-the-shoulder two-shot favoring his face to catch his half-second eye flick" },
      { "window": "17-27s", "move": "subtle 30-degree lateral arc right as she rises and closes the distance to inches apart, keeping both profiles locked in tight frame" },
      { "window": "27-38s", "move": "handheld breathing urgency kicks in—camera floats inches closer between their faces as she erupts and he grabs her wrist" },
      { "window": "38-45s", "move": "smooth slow glide past her right shoulder as she exits foreground into soft blur, stopping dead-still on a tight close-up of his hollowed-out face alone" }
    ],
    "focus_pulls": "starts split across hallway, pulls sharp onto his eyes at 12s, shifts smoothly to her reddening eyes at 28s, locks onto his wet eyes alone from 40-45s"
  },
  "acting_progression": [
    { "window": "0-8s", "beat": "Complete silence. He enters casually, stops short seeing her awake. She studies him without frowning." },
    { "window": "8-17s", "beat": "She asks softly. He hesitates half a beat—eyes flicking left—then forces a smooth smile and lies." },
    { "window": "17-27s", "beat": "She lets out a short, amused laugh, stands, and steps inches from him with a quiet tell. His smile dies; he snaps coldly." },
    { "window": "27-38s", "beat": "Two seconds of dead stunned silence, throat locking. Then a hoarse, ugly gasp tears into a trembling shout. His armor collapses; he grabs her wrist in panic, she rips free, and his voice breaks." },
    { "window": "38-45s", "beat": "Her anger vanishes instantly. She wipes her wet cheek, speaks one flat word, and walks past camera. He stands hollowed out, eyes wide and glistening." }
  ],
  "audio_and_dialogue": {
    "language": "Japanese",
    "acoustics": "quiet nocturnal room tone, rain on tall glass, close breath, no music, no subtitles",
    "lines": [
      { "speaker": "woman", "time": "9s", "delivery": "soft, casual", "text": "「誰といたの？」" },
      { "speaker": "man", "time": "13s", "delivery": "half-beat pause, overly smooth", "text": "「仕事の先輩だよ。」" },
      { "speaker": "woman", "time": "19s", "delivery": "after dry laugh, eerily tender", "text": "「嘘つく時、いつも左見るね。」" },
      { "speaker": "man", "time": "23s", "delivery": "cold, clipped snap", "text": "「監視してるのかよ。息が詰まるんだ。」" },
      { "speaker": "woman", "time": "30s", "delivery": "after 2s silence, raw hoarse shout", "text": "「息が詰まる！？ ……ふざけんなよ！」" },
      { "speaker": "man", "time": "35s", "delivery": "panicked, broken whisper", "text": "「……待って。今の、違う。」" },
      { "speaker": "woman", "time": "40s", "delivery": "flat, final, barely audible", "text": "「知ってる。」" }
    ]
  },
  "negative_constraints": ["no cuts", "no prop throwing", "no glossy skin", "no score", "no subtitles"]
}
```

### K45-013 — Kling 4.5 45s Multi-Cut Storyboard by @ozansihay (45s)
- **Creator**: [@ozansihay](https://x.com/ozansihay/status/2132192164897796275) · **Category**: `45s-long-form` · **Duration**: `45.04s` · **Aspect**: `16:9` · **Likes**: `131`

```text
Üçüncü boyutuna kavuşmak isteyen 2 boyutlu bir kağıt karakterin hikayesi…

Kling 4.5 Preview ile 1080p testlerime devam ediyorum. Yeni model, tek bir prompt ile 45 saniyeye kadar çoklu sahne, farklı kamera açıları, senkron diyalog ve sinematik geçişler üretebiliyor.

Kling 4.5 amiral gemisi modeli çok yakında!

@Kling_AI

#KlingAI45Preview #KlingAICPP tanıtım
```

### K45-014 — how to turn a manga page into anime with GPT-6.3 Astra + Higgsfield
- **Creator**: [@sulfursz](https://x.com/sulfursz/status/2132538983020409120) · **Category**: `i2v-first-last-frame` · **Duration**: `23.96s` · **Aspect**: `1:1` · **Likes**: `122`

```text
how to turn a manga page into anime with GPT-6.3 Astra + Higgsfield Kling 4.5:

> draw: ask GPT-6.3 Astra for an original manga page, your own characters, clear panels, one action per panel

> frame: crop the strongest panel and use it as your start frame, add the next beat as the end frame

> direct: prompt the motion, camera and sound... "she draws the blade, camera pushes in, steel rings"

> draft: run it in 480p and fix whatever moves wrong

> render: happy with it? take it to 1080p

> price: Higgsfield has the lowest prices on the market for Higgsfield Kling 4.5, so iterate away

ngl i thought this would take way more work than it did, but this workflow made the manga storyboard much easier..
```

### K45-015 — [JA] Test (Kling 4.5 preview)
- **Creator**: [@IntLab0000](https://x.com/IntLab0000/status/2132209683473784872) · **Category**: `i2v-first-last-frame` · **Duration**: `45.04s` · **Aspect**: `16:9` · **Likes**: `104`

```text
Test (Kling 4.5 preview)

出来ること、出来ないことなどわかってきて、よりダイナミックに動かせるようになりました。45秒無編集の動画素材で、今回は音楽も動画のものそのままです。

せっかくなので、少し絵柄のスタイルも変えて、もはや少し懐かしい「絵コンテ手法」がKling 4.5で使えるかのかも試しました。First frameで参照して一瞬写し、その後すぐにカットを切り替えています(Omniモードが実装されれば、この古代のテクニックは不要です)。

添付画像通り、絵コンテをとても正確に踏襲しながら各コマを繋いでくれいて感心しました。11コマ目だけは異なってしまったのと、タイムスタンプのずれはありましたが、滑らかな動きで無理なく繋ぐのを優先しているのかもしれません。

自分はやはりモデルに任せたダイナミズムが好きなので、絵コンテ無しで生成するかもしれません。
でも、絵コンテ有りでもここまでノーカットでぐんぐん動かせると、本当に本当に楽しいです。

#KlingAI @Kling_ai
```

### K45-016 — [JA] Kling 4.5 Preview
- **Creator**: [@VRGSKtaQwz7ECBb](https://x.com/VRGSKtaQwz7ECBb/status/2131922105113727141) · **Category**: `i2v-first-last-frame` · **Duration**: `45.04s` · **Aspect**: `16:9` · **Likes**: `80`

```text
Kling 4.5 Previewを先行体験させていただきました。

1枚のイラストから、45秒の動画を生成してもらいました。AI動画は「雨」や「風に揺れる木」の表現が苦手なのですが、今回はかなり自然な感じですね！ ※手からこぼれる雫の表現が大盛ですね😊

カットを重ねるとキャラクターの雰囲気が少し変わってしまうところはありますが、1カット目は元のイラストの雰囲気を残したまま動いてくれています。今回はお試しということもあり、少し長めの動画を生成してもらいましたが、1カット目だけならもう100点かなあと思います！😊
#KlingAI @Kling_ai
```

### K45-017 — Kling 4.5 Preview woke up and decided to flex on everyone (44s)
- **Creator**: [@n__deborah](https://x.com/n__deborah/status/2132499637143732538) · **Category**: `commercial-product` · **Duration**: `44.2s` · **Aspect**: `16:9` · **Likes**: `78`

```text
Kling 4.5 Preview woke up and decided to flex on everyone.

I had two giant mechs clashing swords in mind, and Kling 4.5 Preview NAILED it.

The sparks, the metallic clashes, the sheer weight behind every hit — SO good.

And that camera transition? Silky smooth.

It brought my idea to life exactly how I pictured it.
```

### K45-018 — STOP THINKING IN 5-SECOND CLIPS. AI VIDEO IS READY FOR MORE
- **Creator**: [@VermaAakash3](https://x.com/VermaAakash3/status/2132439002951426152) · **Category**: `commercial-product` · **Duration**: `45.1s` · **Aspect**: `16:9` · **Likes**: `72`

```text
STOP THINKING IN 5-SECOND CLIPS. AI VIDEO IS READY FOR MORE.

That’s what makes Kling 4.5 Preview so interesting to me.

Native 45-second generation gives a scene much more room to develop. Instead of jumping between disconnected moments, you can let the action play out, follow a character’s reactions, and keep the camera moving with the story.

That’s a pretty big shift in what I think about AI video creation.

Kling 4.5 Preview is already looking competitive alongside Seedance 2.5.

And we’re only seeing the Preview?!
```

### K45-019 — [JA] Kling 4.5 Preview
- **Creator**: [@studio_oneroom](https://x.com/studio_oneroom/status/2131594380238623141) · **Category**: `i2v-first-last-frame` · **Duration**: `41.45s` · **Aspect**: `16:9` · **Likes**: `71`

```text
Kling 4.5 Preview 先行体験

やばい！
王者復活か！？
去年の今頃、動画生成AI界の王といえばKlingでした。

あのKlingが遂に凄いモデルを投入してきました。
Kling4.0から別次元に進化しています！！

スタートフレームにリファレンス画像を1枚だけ入れて生成してこれですからね。
Omuniリファレンスが来たら相当凄いことになりそうです。

映像の綺麗さで言ったらやっぱりKlingですかね〜

@Kling_ai
#KlingAI
```

### K45-020 — Kling 4.5 Preview test - Typography (45s)
- **Creator**: [@GlitterPixely](https://x.com/GlitterPixely/status/2132486054884122638) · **Category**: `commercial-product` · **Duration**: `45.0s` · **Aspect**: `16:9` · **Likes**: `70`

```text
Kling 4.5 Preview test - Typography ✨

Initial thoughts on the model so far:

It listens to EVERYTHING, that's its superpower but it can also be a trap.

Restrained looks hold up best. Limited color palettes and painted styles stayed consistent the longest for me.

Perfect typography, even kanji I didn't ask for, so there is some liberty there.

Characters stay on model but a strong image goes along way.

Anime techniques work. Impact frames, smears, switching to rough sketch lines, and shots from the character's point of view all showed up nicely. 

Prompt below for this one.
```

### K45-021 — Kling 4.5 preview (45s)
- **Creator**: [@IamEmily2050](https://x.com/IamEmily2050/status/2131738668889247793) · **Category**: `commercial-product` · **Duration**: `45.03s` · **Aspect**: `16:9` · **Likes**: `64`

```text
Kling 4.5 preview 
First frame +Last Frame.

{
  "pacing": "45s, 16:9, photoreal live-action Korean drama. One continuous take from First Frame to Last Frame. A tense breath before the first word at 1.0s. Clipped restraint turns defensive by 3.6s, then erupts at 7.0s. The argument peaks on his last cry at 21.5s. Let the silence between words last until a sob turns into laughter. They briefly sound like a couple again. Her voice steadies at 38.0s. Leave the last four seconds to her departure and his reaction.",
  "continuity_locks": {
    "identities_and_room": "Seoul penthouse at midnight. Screen left, a 22-year-old Korean woman looks up to the right. Long black hair swept behind one ear, pearl drop earring, champagne silk off-shoulder blouse with long sleeves, slim ring on the near hand. Screen right, a taller 24-year-old Korean man looks down to the left. Swept black hair, open black shirt, black peak-lapel jacket. Keep the veined marble pillar and taupe drape at left, rain-streaked glass and blue-tipped Namsan Tower in the gap between them. Warm ivory light on skin and silk, cool window light along their edges.",
    "tear_persistence": "Wet lower lids at the start. Her first visible tear runs down the near cheek around 9.5s. His cheek is wet by 20s. Keep the tracks through the laughter, her exit and his final bow.",
    "mouth_control": "Speak each line once in natural Seoul Korean. Only the named speaker articulates the words. At 7.0s her interruption overlaps the tail of his last syllable. Elsewhere the listener reacts with eyes, jaw and breath. Laughs, sniffs and sobs are spontaneous sounds."
  },
  "camera_direction": {
    "lens": "Eye-level, intimate 50mm anamorphic T1.4 look. Keep both near eyes legible against soft oval city lights. Preserve natural skin texture and the fine highlights on wet cheeks.",
    "timeline_moves": [
      {
        "window": "0.0-7.0s",
        "move": "Start tight on their opposing profiles. Drift slightly sideways and ease wider as she draws back. Stay on the same side of their eyeline."
      },
      {
        "window": "7.0-21.6s",
        "move": "Hold a steady chest-up two-shot. Keep their faces in profile and leave the lower centre clear for his trembling hand, her grip on the lapels and his hands covering hers."
      },
      {
        "window": "21.6-38.0s",
        "move": "Ease almost imperceptibly closer as her sob breaks into a laugh. Keep both faces together when she looks down and when he closes his eyes."
      },
      {
        "window": "38.0-45.0s",
        "move": "Let their hands slip down through the bottom of frame. Stay with him as she leaves screen left. Settle into the Last Frame with him right of centre, the rainy window and dark armchair visible in the space she leaves."
      }
    ]
  },
  "directed_performance_timeline": [
    {
      "window": "0.0-3.6s",
      "speaker": "woman",
      "line": "그만해. 다 끝난 마당에 끝까지 착한 척하지 마.",
      "vocal_direction": "A short nasal inhale, then start at 1.0s. Low, clipped 그만해. Quicken the rest and bite down on 착한 척.",
      "speaker_acting": "Hold his gaze. Draw the upper body back slightly by 3.0s, chin up, eyes wet.",
      "listener_acting": "He leans in with lips parted, then closes his mouth and tightens his jaw.",
      "end_state": "A small gap opens between their faces."
    },
    {
      "window": "3.6-7.0s",
      "speaker": "man",
      "line": "내가 언제 착한 척했어? 너야말로 아까부터 사람 비참하게 만들잖아!",
      "vocal_direction": "Answer immediately in a defensive baritone. Catch a breath near 5.0s, then press harder and louder through 비참하게 만들잖아!",
      "speaker_acting": "Lean into the gap. Brows draw together and the muscles in his neck tighten.",
      "listener_acting": "She holds her ground, lips pressed tight. Her chin lifts as she takes in the word 비참하게.",
      "end_state": "She starts her reply over the very end of his last syllable."
    },
    {
      "window": "7.0-11.1s",
      "speaker": "woman",
      "line": "비참해? 삼 년을 만나놓고 헤어지잔 말을 그렇게 깔끔하게 하는데, 누가 비참해!?",
      "vocal_direction": "Pitch jumps on 비참해? A quick breath, then rush through the three years together. The final question breaks into a shout.",
      "speaker_acting": "Lean in, then pull back a fraction on 깔끔하게. A tear clears the lower lashes and runs down her cheek around 9.5s.",
      "listener_acting": "His mouth softens as he listens. His lower lids fill while he holds her gaze.",
      "end_state": "Her cheek is wet and his composure is slipping."
    },
    {
      "window": "11.1-13.9s",
      "speaker": "man",
      "line": "깔끔해 보여, 이게!? 나 지금 손 떨리는 거 안 보여!?",
      "vocal_direction": "Snap back on 깔끔해 보여, 이게!? Catch a short breath. His voice strains upward on 안 보여!?",
      "speaker_acting": "Look down at 12.4s. Raise the right hand between them at 12.7s, just below his chin. The partly curled fingers tremble.",
      "listener_acting": "Her eyes drop to his fingers around 13.0s and return to his face by 13.8s.",
      "end_state": "His right hand is still visible between them as she answers."
    },
    {
      "window": "13.9-17.9s",
      "speaker": "woman",
      "line": "안 보여! 넌 아까 내 구두끈 풀렸을 때도 묶어줬잖아! 헤어지러 나온 사람이 어떻게 그래!?",
      "vocal_direction": "Fire back 안 보여! Keep 구두끈 and 묶어줬잖아 clear in one fast, tearful rush. 어떻게 그래 breaks into an open cry.",
      "speaker_acting": "Reach up with both hands at 14.6s. Grip one upper lapel in each fist at 14.8s. Pull him close once by 15.0s and keep both grips.",
      "listener_acting": "He glances down, startled. His raised hand drops clear by 15.4s. His shoulders give way as she cries.",
      "end_state": "Both fists stay high on his jacket. He has yet to touch her hands."
    },
    {
      "window": "17.9-21.6s",
      "speaker": "man",
      "line": "넘어질까 봐 그랬어! 헤어져도 네가 다치는 건 싫으니까, 왜!",
      "vocal_direction": "Shout the first sentence, catch a breath, then let the confession pour out. Break sharply on a separate 왜! around 21.1-21.5s.",
      "speaker_acting": "Dip toward her. At 19.4s cover each of her fists with one of his hands and press them to his chest. A tear runs down his near cheek as his voice gives out.",
      "listener_acting": "Her clenched hands go still. The anger falls out of her brow. She stares up at him, lips parted.",
      "end_state": "His mouth closes on a sob. Both hands remain over hers."
    },
    {
      "window": "21.6-28.7s",
      "speaker": "woman",
      "line": "미치겠다, 진짜... 헤어지는 날까지 넘어질까 봐 걱정을 해?",
      "vocal_direction": "Leave 21.6-23.9s for the fading shout, ragged breaths and rain. A sob escapes in two short pulses of laughter. Begin the words around 24.5s. Take a breath after 진짜.",
      "speaker_acting": "Her shoulders lift and a small smile breaks through tears. Dip her chin toward their hands around 26-27s. Find his eyes again by 28.6s.",
      "listener_acting": "He watches her seriously. His fingers soften around her fists while keeping contact.",
      "end_state": "Her smile trembles. Their hands remain together at his lapels."
    },
    {
      "window": "28.7-33.5s",
      "speaker": "woman",
      "line": "우리 진짜 지긋지긋하게 못 헤어진다, 그치?",
      "vocal_direction": "One more gasping laugh around 29.0s. Speak softly from 29.9s to about 32.7s, with the familiar upward turn of 그치? Exhale.",
      "speaker_acting": "Let the smile open briefly, then fade as she says 못 헤어진다. Watch him for an answer.",
      "listener_acting": "He closes his eyes, dips his head and gives a small, crooked, pained smile by 33.1s.",
      "end_state": "His eyes are closed. Their hands are still joined."
    },
    {
      "window": "33.5-38.0s",
      "speaker": "man",
      "line": "그러게. 죽을 만큼 연습했는데도 안 되네.",
      "vocal_direction": "A quiet, hoarse 그러게. Sniff around 34.3s. Resume near 35.0s and let 안 되네 fall away by 36.9s. Leave a breath of silence.",
      "speaker_acting": "Begin with eyes closed. Let the crooked smile fade, then lift his eyes to hers.",
      "listener_acting": "She steadies her breathing. Her expression settles as she looks directly at him.",
      "end_state": "Both faces are still. He continues to hold her hands until she speaks."
    },
    {
      "window": "38.0-45.0s",
      "speaker": "woman",
      "line": "다신 묶어주지 마. 이제 혼자 걸을게.",
      "vocal_direction": "Quiet, steady and clear. First sentence from 38.0s to 39.1s. Pause about 0.65s. Finish the second sentence by 40.9s. No more words.",
      "speaker_acting": "Slide both hands down and free during the first sentence, 38.2-38.7s. Hold his gaze through 걸을게. Draw back at 41.0s, turn left at 41.4s and clear the left edge by 41.9s.",
      "listener_acting": "His fingers loosen. One hand hangs near his chest before dropping out of frame by 42.2s. He watches her go without reaching. Close his eyes briefly at 42.9s and bow his head down-left by 43.3s.",
      "end_state": "Hold his bowed profile until 45.0s. Eyes open and downcast, lips slightly apart, a tear catching the light. Her footsteps recede across the empty left side of the frame."
    }
  ],
  "acoustics": "Close, clear voices with a short room reflection on the loudest cries. Soft rain on thick glass. A faint sustained tone under the opening fades as the argument peaks. Silk and jacket rustle at 14.8s. Let the tail of 왜! decay into breathing. Six soft receding footfalls from about 41.4s to 44.7s, then rain.",
  "negative_constraints": [
    "No cuts, fades, flashbacks or shoe inserts.",
    "No camera orbit, reverse angle or pan after her.",
    "No face, wardrobe or room changes.",
    "No extra hands, repeated lapel grab or early release.",
    "No dry cheeks after tears fall.",
    "No sustained grin or spoken laughter syllables.",
    "No extra dialogue, music swell, captions or on-screen text."
  ]
}
```

### K45-022 — Kling 4.5 Preview (45s)
- **Creator**: [@AI__TSUBAKI](https://x.com/AI__TSUBAKI/status/2131365359529918498) · **Category**: `cinema-action-vfx` · **Duration**: `45.04s` · **Aspect**: `16:9` · **Likes**: `63`

```text
Kling 4.5 Preview
- Up to 45s in one generation
- Stronger motion and camera work
- Better texture, text, music and SFX
- Draft Mode: test in 480p, render in 1080p

The music is especially impressive.
Shots cut to the beat, and the handheld work looks great.

@Kling_ai #KlingAI
```

### K45-023 — Good morning, everyone, I hope you have a great day. I feel like thi
- **Creator**: [@Alin_Reaper05](https://x.com/Alin_Reaper05/status/2132383621302440198) · **Category**: `45s-long-form` · **Duration**: `45.04s` · **Aspect**: `16:9` · **Likes**: `59`

```text
Good morning, everyone, I hope you have a great day. I feel like this week is going to be insane again, with lots of new models for us to try and test. 😉 Here is another Kling 4.5 Preview video. You can find the prompt below, btw. 😊
```

### K45-024 — Kling 4.5 Preview Prompt Share (30s)
- **Creator**: [@aiIgnatius](https://x.com/aiIgnatius/status/2131774813974696376) · **Category**: `commercial-product` · **Duration**: `30.04s` · **Aspect**: `1:1` · **Likes**: `54`

```text
Kling 4.5 Preview Prompt Share:

Cinematic 30-second sequence of a woman practising her sword skills in the middle of an empty suburban street intersection at dusk. She has freckled sun-kissed skin, pale blue-green eyes, full lips and voluminous wavy blonde hair inside an ornate copper astronaut-style bubble helmet with a clear glass visor. The helmet is studded with rivets and crowned with a jewelled ornament of turquoise, coral-red gems, pearls and tiny gold trinkets, with matching jewelled hair clips inside. She wears a burnt-orange silk spacesuit with a high collar, heavily embellished with turquoise, coral, pearl and gold beadwork in ornate baroque patterns. She wields a long steel sword with a dark blade engraved in ornate black-and-gold filigree and a carved bronze crossguard. Behind her is a vintage mint-green 1950s car with glowing round headlights, under hanging traffic lights, telephone poles and power lines, with retro storefronts, glowing street lamps and soft neon signs against a dusky blue-grey sky. 0:00–0:03: a close-up through the visor as her calm blue-green eyes focus, her breath faintly fogging the glass, the sword held upright beside her face. 0:03–0:06: a low-angle wide shot as she steps forward into the intersection and swings the sword in a smooth figure-eight, the blade catching the warm street lights. 0:06–0:09: a side tracking shot following a fluid sequence of slashes and spins, the jewelled embroidery shimmering with every movement. 0:09–0:12: a slow-motion macro shot of the engraved blade slicing through the air, light glinting along the filigree, dust particles swirling. 0:12–0:15: an over-the-shoulder shot from behind her helmet as she lunges toward the camera, the vintage car's headlights blazing in the background. 0:15–0:18: a close-up on her gloved hand twisting the bronze grip, then a whip-pan to her feet pivoting on the asphalt. 0:18–0:22: a fast orbit around her as she performs a spinning strike, the blade sweeping in a wide arc while the street lights and traffic signals blur around her. 0:22–0:25: an overhead drone shot looking straight down at the intersection as she moves through a precise series of footwork drills on the painted road lines. 0:25–0:28: a low ground-level shot as she finishes with a powerful downward strike, the blade stopping inches above the asphalt, and holds the pose. 0:28–0:30: a slow push-in on her face through the visor as she raises the sword upright again, the traffic light changing to green behind her, and she gives a confident stare into the lens. Photorealistic editorial fashion-film look, 35mm film grain, 8K detail, 24fps, anamorphic lens, shallow depth of field, slow motion on key strikes, a dusky teal-and-copper colour grade with warm orange street-light glow, cool and stylish yet powerful. Audio: the sharp whoosh of the blade, metallic rings, footsteps on asphalt, a faint helmet breathing echo, a distant traffic hum and buzzing street lamps, and a moody, driving synth-and-percussion score. Avoid changes to her face or identity, distorted hands or extra fingers, a warped sword or helmet, morphing jewellery, flicker, on-screen text, watermarks and jittery camera.
```

### K45-025 — This result genuinely surprised me (45s)
- **Creator**: [@ozansihay](https://x.com/ozansihay/status/2131635028056490172) · **Category**: `commercial-product` · **Duration**: `45.07s` · **Aspect**: `9:16` · **Likes**: `51`

```text
This result genuinely surprised me.

The starting frame was created in Midjourney, and everything else came from a single prompt. Kling generated a song that’s almost on par with Suno’s quality and created a cinematic music video with synchronized lip movements.

Another early access experiment with Kling 4.5 Preview. The upcoming flagship model is looking seriously impressive.

@Kling_AI #ad

#KlingAI45Preview #KlingAICPP
```

### K45-026 — The exact kind of AI fight scene we want more of (26s)
- **Creator**: [@DataChaz](https://x.com/DataChaz/status/2132573568601133361) · **Category**: `dialogue-audio-drama` · **Duration**: `25.82s` · **Aspect**: `16:9` · **Likes**: `50`

```text
The exact kind of AI fight scene we want more of.

A confrontation that feels raw and grounded.

The body language, contact, and momentum all land.

@Kling_ai's Kling 4.5 Preview is handling these close-up action sequences at an impressive level.

Staging a dramatic fight is easy enough.

Making the movement feel this convincing sets it apart
```

### K45-027 — Having waaay much fun with Kling 4.5 Preview @Kling_ai (67s)
- **Creator**: [@mxvdxn](https://x.com/mxvdxn/status/2131932051725275436) · **Category**: `benchmarks-comparisons` · **Duration**: `66.99s` · **Aspect**: `16:9` · **Likes**: `49`

```text
Having waaay much fun with Kling 4.5 Preview @Kling_ai 

Can't believe they've come this far. I've always been their loyal CPP and I know the struggle of competing with huge models, but I guess it's starting to pay off really well.

Kling has always been good with its raw camera aesthetic since 2.0 and if you've been following me for a while, you know it's an aesthetic I enjoy so much. But they've struggled a lot with dynamic motion, which in some cases can be really challenging. These results, however, are surprisingly good.

I'm also surprised that for a straight 45-second prompt, the footage feels almost entirely clean. It's a bit different with Seedance 2.5. When you do a straight 30-second prompt, you have that fear that there might be 2 or even 5 seconds that could go really wrong (and they always do lol).

But here, it's very minimal. The footage is almost entirely clean. I only need to get rid of 1–2 seconds of footage that I don't need. But this is just for action scenes so far. I think I need to move on to other case studies.

I guess once they add that Omni-Reference feature, it'll be perfect.

#KlingAI45Preview #KlingAICPP
```

### K45-028 — Kling 4.5 Image-to-Video Keyframe Demo by @CuiMao (16s)
- **Creator**: [@CuiMao](https://x.com/CuiMao/status/2132569283519742094) · **Category**: `i2v-first-last-frame` · **Duration**: `16.04s` · **Aspect**: `1:1` · **Likes**: `49`

```text
做 AI 动漫的时候，最难的一直是手绘感和物理重量能同时到位。
用 GPT-6.3 Astra 画漫画页，再交给 Higgsfield Kling 4.5 做成动画，动作节奏和打击感比以前稳很多。拳头不会飘着的感觉，单条最长能到45秒，够做一个完整小场景。
我一直合作的 Higgsfield 对 Higgsfield Kling 4.5 的价格目前市场最低。而且有草稿模式，可以先用 480p 快速试动作和分镜，再出 1080p。他们的 MCP 连 Codex 和 Claude 也挺方便。
```

### K45-029 — [JA] Kling 4.5 Preview
- **Creator**: [@studio_oneroom](https://x.com/studio_oneroom/status/2132441537543815294) · **Category**: `cinema-action-vfx` · **Duration**: `45.08s` · **Aspect**: `16:9` · **Likes**: `49`

```text
Kling 4.5 Preview 先行体験

結構、何本も生成して試しましたけど Kling 4.5 マジで素晴らしいです。

・まず絵が素晴らしいです。この映像は完全にt2vでプロンプトのみで生成しています。
・プロンプトの通りがとてもいいです。この映像もかなりのカット数になっていますが、しっかりと効いてくれています。

絵が良くてプロンプトがしっかり通る。
あれ？
他に大事な事って何かありましたっけ

@Kling_ai
#KlingAI
```

### K45-030 — One 45-second generation in Kling 4.5 Preview with no cuts
- **Creator**: [@HBCoop_](https://x.com/HBCoop_/status/2132219829042258103) · **Category**: `45s-long-form` · **Duration**: `45.04s` · **Aspect**: `16:9` · **Likes**: `44`

```text
One 45-second generation in Kling 4.5 Preview with no cuts.

The Kling 4.5 flagship model is coming soon.

→ @Kling_AI

#KlingAI45Preview #KlingAICPP

Text to video prompt below:
```

### K45-031 — One of my first tries with Kling 4.5 Preview (Early access)
- **Creator**: [@gillesguerraz](https://x.com/gillesguerraz/status/2131416055134216523) · **Category**: `dialogue-audio-drama` · **Duration**: `10.04s` · **Aspect**: `16:9` · **Likes**: `43`

```text
One of my first tries with Kling 4.5 Preview (Early access)  

Up to 45s in a single generation, Draft Mode, better prompt adherence & character performances.  

Kling 4.5 flagship model is coming soon.

@Kling_ai

#KlingAICPP 

(Simple) Prompt : Multishot : man is riding a wild bull, rodeo, fast smash cuts, shaky handheld camera, motion blur, intense action.
```

### K45-032 — [JA] Kling 4.5 Preview× GPT-6.3 Astra
- **Creator**: [@wtry1102](https://x.com/wtry1102/status/2131905596303810816) · **Category**: `i2v-first-last-frame` · **Duration**: `102.0s` · **Aspect**: `16:9` · **Likes**: `38`

```text
Kling 4.5 Preview　× GPT-6.3 Astra
水引ルネ /『SKYLINE』

引用元にあるKling4.5Previewで45秒生成した
ライブ映像の音源のメロがあまりに好みすぎたので
SUNOで1曲に仕上げて、さらにKling4.5Previewで
2本の45秒動画を作り素材にして楽曲に合わせて
ワンハーフ分を69カット・90秒のアニメライブMVに再構成。

カット割り、音ハメ、リップシンク調整、カラグレ、VFXまでをCodexのGPT-6.3Astraで実行。
演出の方向性を伝え、仕上がりを見ながら修正指示を出し完成。
キャラシートからのI2Vでの作成なので
背景の一貫性やキャラの作画にブレがありますが、
Kling4.5Previewでも6.3Astra使えば
こんな風に作れてしまいます。

セルアニメの質感はさすがKling4.5ですが、
VFXの演出質感はHappyWanのほうが好みかな・・・
このあたりはプロンプト調整が必要かも
#KlingAI
```

### K45-033 — here's how to make an anime fight scene that actually holds together
- **Creator**: [@neviannn](https://x.com/neviannn/status/2132558285769150746) · **Category**: `i2v-first-last-frame` · **Duration**: `29.06s` · **Aspect**: `4:3` · **Likes**: `38`

```text
here's how to make an anime fight scene that actually holds together... start from manga, not from a prompt

idea is simple: draw story as manga panels first, then animate those panels shot by shot

how it's made:

→ GPT-6.3 Astra draws manga page, convenience store at night, rain outside, two characters facing off
→ each panel becomes a keyframe... standoff at counter, jump through shattering glass, close-up clash
→ Kling 4.5 animates panels one by one and keeps same faces, coats and lighting between shots
→ fight moves from store aisles out into rain, sparks off blade, water splashing under every hit
→ shots get cut together into one 30 second sequence with sound

what you see:

→ characters stay on model from first frame to last, no drifting faces
→ camera follows page layout, wide shots, motion, then tight close-up at the end
→ black and white panels turn into full anime look with color, rain and neon light

manga page in, anime episode out
```

### K45-034 — What will humanity remember when Mars becomes home? (45s)
- **Creator**: [@JohnnyWang8802](https://x.com/JohnnyWang8802/status/2131514529595179445) · **Category**: `i2v-first-last-frame` · **Duration**: `45.04s` · **Aspect**: `9:16` · **Likes**: `34`

```text
What will humanity remember when Mars becomes home?

One image. One prompt. 45 seconds of cinema.

My first experiment with Kling 4.5 Preview.

Six cinematic shots. One single generation.

I'm genuinely impressed by how precisely it follows complex directorial instructions, from shot timing and camera movement to emotional storytelling.

THE FIRST ONES — A Memorial on Mars.

We call it Earth. They call it history.
```

### K45-035 — The future of robotics isn't just about what machines can do, but wh
- **Creator**: [@CurieuxExplorer](https://x.com/CurieuxExplorer/status/2131387768886685996) · **Category**: `45s-long-form` · **Duration**: `45.04s` · **Aspect**: `16:9` · **Likes**: `33`

```text
The future of robotics isn't just about what machines can do, but what they can help humans do 🦾

A bionic arm concept visualized with Kling 4.5 Preview (early access). 45s in 1080p.

.@Kling_ai's full 4.5 flagship is coming soon!
#KlingAI45Preview #KlingAICPP
```

### K45-036 — [JA] Kling 4.5
- **Creator**: [@yuuuki_ai](https://x.com/yuuuki_ai/status/2132449544701186158) · **Category**: `i2v-first-last-frame` · **Duration**: `46.5s` · **Aspect**: `16:9` · **Likes**: `33`

```text
Kling 4.5触ってみた感想。
@Kling_ai 

他モデルより完全に勝ってるかと言われるとまだ微妙。

リファレンスが使えないから
「これ！」って映像をピンポイントで作るのはまだ厳しい。

ただカメラワークと動きのクオリティは今のところ頭一つ抜けてる気がする。

ただ結局、アイデアが弱いと高品質なゴミになるだけなんだよな。
45秒みんなが作れるようになったら、45秒自体の価値は下がる。

技術が上がるほど、作り手のセンスと人間味がより試される感じがする。

そんなこと考えて作った初生成
「うんこ漏らす男の子」
```

### K45-037 — Kling 4.5 FREESTYLING? (45s)
- **Creator**: [@plasm0](https://x.com/plasm0/status/2132137848446804431) · **Category**: `commercial-product` · **Duration**: `45.04s` · **Aspect**: `16:9` · **Likes**: `32`

```text
Kling 4.5 FREESTYLING?

Here's a beatbox + freestyle 45-sec sample of TWO prompt versions:

Lyric prompted vs. Completely freestyle version (check the prompt - NO lyrics provided!)

#KlingAI45Preview #KlingAICPP 

First the prompted version:
Prompt-
Raw, photorealistic underground street-performance footage in a graffiti-covered concrete pedestrian underpass, filmed like a real handheld music video on Sony FX3 cameras with fisheye and wide lenses. Available practical light only: tall LED tube lights on stands in cool white and pale blue, with a few red ones, and haze rolling along the floor. Aggressive handheld energy, snap-zooms, whip pans and camera shake that hits on the beat. Real-time speed with no slow motion and no polished CGI look. Two young Korean performers in their mid-20s: BEATBOXER, in a black bucket hat, oversized black t-shirt and heavy silver Cuban link chain; and RAPPER, with bleached white-blond messy hair and an open black-and-white track jacket over a bare chest with a thin silver chain. Their mouths, cheeks, throats and breathing must sync exactly to every sound. The music is performed entirely by the beatboxer's mouth, with no backing track. The tempo is 170 BPM drum and bass.
0–7s: An extreme fisheye close-up on the beatboxer's face. He launches into a fast, technical drum-and-bass beatbox pattern: deep throat bass, sharp inward K snares and crisp hi-hats. "B-tss-K-tss, B-B-tss-K, B-tss-K-tss-K." His cheeks balloon and snap inward with each bass hit, the neck tendons straining and sweat flying. He adds a lip roll "brrrrrrr" and a rising siren "weeeeee-ooooo". The camera shakes on every kick.
7–15s: A hard cut on the beat. The rapper leaps into frame beside him, landing on the downbeat, and launches into an insanely fast, clearly articulated English double-time flow while the beatbox continues underneath without stopping. His lips, jaw and tongue move with blurring speed, perfectly lip-synced, and his hands flick in rapid precise gestures on every syllable:
RAPPER: "Tunnel vision, I'm the one on a mission, hit the switch and the system start glitchin', now listen — every syllable's a missile, precision, sixteen in a second, supersonic diction!"
Onlookers start gathering at the edges of the frame, phones going up.
15–22s: The camera orbits the two of them handheld as the crowd thickens behind. The rapper accelerates without breathing:
RAPPER: "Concrete underneath, I'm a beast with the leash off, speakers in the street and the heat got the lid off — breathe in, breathe out, beat in his throat, every note's a lightning bolt, every bar a thunder stroke!"
The crowd reacts with overlapping shouts over the music: "OHHHH!" "Yo, yo, YO!" "Run it back!"
22–28s: Beat switch. The beatboxer drops the tempo into a heavy dubstep halftime: a massive mouth-made wobble bass, "BWAAAMP-wub-wub-wub-BWAAAMP," vocal scratches "wika-wika-wika," and a sub-bass that makes the camera vibrate. The rapper bobs his head, steps back and laughs, letting him have the spotlight. The crowd screams.
28–35s: Back to 170 BPM. A call-and-response battle in which the two overlap and play off each other. The rapper fires a line, and the beatboxer answers instantly with a mouth-made turntable scratch and snare roll, then they overlap.
RAPPER: "Can you keep up?"
BEATBOXER (scratching): "Ki-ki-ki-chk-chk-ZZZT!"
RAPPER: "Can you keep UP?"
BEATBOXER: "BRRRRRT-tss-K!"
The crowd chants along in sync: "KEEP UP! KEEP UP!"
35–41s: Climax. The rapper goes triple-time, the fastest bars yet, spit spraying in the backlight, while the beatboxer builds a rising snare roll with the bass pumping harder:
RAPPER: "Lyrical acceleration, heavy-weight elevation, the whole nation's waitin' on the detonation, so here's the information — no hesitation, no imitation, this is the CELEBRATION!"
The haze swirls as the crowd surges forward with phones high.
41–45s: The beatboxer cups a hand around his mouth and hits a massive mouth-made bass drop, "BOOOOOOM," as the rapper screams the final line straight into the lens: "WE BRING THE WHOLE TUNNEL DOWN!" The crowd erupts, jumping and screaming. The camera snaps into a low-angle wide shot of the two performers at center, haze billowing and the backlight flaring, then holds on the final frame.
Audio priorities: the beatbox must sound like a real human mouth through a single microphone, with breath noise, lip pops and slight distortion on the bass, not a drum machine. The rapper's words must be clearly intelligible even at extreme speed. Concrete tunnel reverb on everything. The crowd noise is layered and overlapping: individual shouts, laughter, whistles and chanting. The audio clips and distorts slightly at the final bass drop.
```

### K45-038 — [JA] THE FLOWER THIEF
- **Creator**: [@renataro9](https://x.com/renataro9/status/2131587410303844825) · **Category**: `cinema-action-vfx` · **Duration**: `45.04s` · **Aspect**: `16:9` · **Likes**: `29`

```text
THE FLOWER THIEF｜花泥棒 🌼

たった一輪の花を摘んだだけなのに、世界が思いもよらない方向へ……。

Kling 4.5 Previewで制作した45秒のファンタジーアドベンチャー。

今回特に驚いたのは、音楽の表現力。

プロンプトには、
「Transition from suspenseful adventure music to gentle warmth during the ending.」
（緊張感のある冒険音楽から、エンディングでは優しく温かみのある音楽へ移行する）
と指定しました。
音楽が切り替わる具体的なタイミングまでは指定していませんが、物語の展開や感情の変化に合わせて、音楽の雰囲気まで自然に変化しています。
映像、キャラクターの演技、カメラワーク、そして音楽。これらを一度の生成で表現できるのは本当にすごい！
@Kling_ai #KlingAI
```

### K45-039 — [JA] Kling 4.5 Preview
- **Creator**: [@kraqvoid](https://x.com/kraqvoid/status/2131290559100920036) · **Category**: `commercial-product` · **Duration**: `45.04s` · **Aspect**: `16:9` · **Likes**: `26`

```text
Kling 4.5 Previewを先行で試させてもらいました。

最初と最後の2枚だけ決めて、あとはAIに任せた45秒一発生成。会話がすごく自然で、45秒あっても世界観が崩れない。Draftモードで流れを確かめてから、1080pで本番がいい流れかも。そうだな！

"You're late."
"You said four."

A crocodile gentleman, a girl in white, and a cup of tea that's still deciding what it wants to be.
45 seconds, one generation — the conversation flows naturally, and the world holds together all the way through. Made with Kling 4.5 Preview.

@Kling_ai #KlingAI
```

### K45-040 — [JA] Kling 4.5 Preview 1080p
- **Creator**: [@neco1751662](https://x.com/neco1751662/status/2131544167985856896) · **Category**: `i2v-first-last-frame` · **Duration**: `45.04s` · **Aspect**: `16:9` · **Likes**: `26`

```text
Kling 4.5 Preview 1080p
#KlingAI #Kling @KlingAI

ワイドショットになると細部が崩れるけれど、この画風でこんなにアニメーションさせてくれるのはテンション上がる！
プロンプト指示も本当簡易な指示言語で、最後に女の子が勝つって事はしたけれどこまかな展開やカット割指示はまったくしていない。
最後の締め方もSEもBGMも演出が本当良い。Kling4.5のセンス良い。
プレビズ作るよりも感覚で動画遊びしながら作りたい人にはとても楽しいモデルになりそう✨
※現在はI2Vのみ利用可能
```

### K45-041 — There has never been a lip-sync model this good. The song lyrics are
- **Creator**: [@ClaraOnAI](https://x.com/ClaraOnAI/status/2132000528095916095) · **Category**: `i2v-first-last-frame` · **Duration**: `45.04s` · **Aspect**: `16:9` · **Likes**: `25`

```text
There has never been a lip-sync model this good. The song lyrics are included in the prompt  🎶

Image: Midjourney V9
Prompt: GPT Astra 6.3
Video: Kling 4.5 Preview
```

### K45-042 — Kling 4.5 Preview is here! (45s)
- **Creator**: [@AngryTomtweets](https://x.com/AngryTomtweets/status/2132495663686623509) · **Category**: `dialogue-audio-drama` · **Duration**: `45.1s` · **Aspect**: `16:9` · **Likes**: `25`

```text
Kling 4.5 Preview is here!

Up to 45 seconds in a single continuous shot, more realistic emotions, crazier action sequences and some seriously impressive camera control.

But holy shit… the camera work is on another level.
```

### K45-043 — Here's my latest short video made using the latest flagship model fr
- **Creator**: [@steftranquillin](https://x.com/steftranquillin/status/2131821036559605770) · **Category**: `cinema-action-vfx` · **Duration**: `45.04s` · **Aspect**: `16:9` · **Likes**: `24`

```text
Here's my latest short video made using the latest flagship model from @Kling_ai : Kling 4.5 Preview.

This time, a "chanbara" movie, where a lonely ronin defeats his opponents 🏯

I keep telling it but it's a major update to me, this model is really good ! It's going to be release pretty soon !

Prompt below 👇🏽

#KlingAI45Preview  #KlingAICPP
```

### K45-044 — Kling 4.5 @Kling_ai first look - and it is incredible! (167s)
- **Creator**: [@davincisdigital](https://x.com/davincisdigital/status/2131379976221995440) · **Category**: `cinema-action-vfx` · **Duration**: `166.62s` · **Aspect**: `16:9` · **Likes**: `23`

```text
Kling 4.5 @Kling_ai first look - and it is incredible!

We have been given early access to the newest updated model from Kling - Kling 4.5. 

Up to 45-second generations. Incredible prompt adherence. And absolutely unmatched cinematic texture handling and camera motion. 

Now we finally have all that it takes to finalize our ODE TO DREAMERS (made entirely with Kling). Coming soon!
```

### K45-045 — Update: i finally got my hands on Kling 4.5 through Higgsfield. This
- **Creator**: [@Aygramm_](https://x.com/Aygramm_/status/2132531508749746358) · **Category**: `45s-long-form` · **Duration**: `27.34s` · **Aspect**: `16:9` · **Likes**: `20`

```text
Update: i finally got my hands on Kling 4.5 through Higgsfield. This is my first test

Prompt in the reply
```

### K45-046 — It isn't just generating the action — it's making the camera work fo
- **Creator**: [@Mr_AI01](https://x.com/Mr_AI01/status/2132496754608414953) · **Category**: `benchmarks-comparisons` · **Duration**: `45.1s` · **Aspect**: `16:9` · **Likes**: `19`

```text
It isn't just generating the action — it's making the camera work for it!
The latest Kling 4.5 Preview is now available! Great cinematography isn't just about pointing a camera at something interesting. It's about knowing when to track a character, when to change perspective, and how to move through a scene to make the action more dramatic. A camera movement can completely change how an audience experiences a moment.
That's why camera direction matters so much in AI filmmaking. When the camera works with the characters and the environment, a generated sequence can feel much more intentionally directed. Seedance 2.5 has shown impressive cinematic possibilities, and Kling 4.5 Preview is pushing creators to experiment with even more ambitious shots.
```

### K45-047 — AI just made this animated short in a single generation (45s)
- **Creator**: [@minchoi](https://x.com/minchoi/status/2132517559983276157) · **Category**: `commercial-product` · **Duration**: `45.1s` · **Aspect**: `16:9` · **Likes**: `19`

```text
AI just made this animated short in a single generation.

@Kling_ai just dropped Kling 4.5 Preview and the results are insane. 🤯

3 wild examples + PROMPTS:

1. PROMPT: "A tabby cat runs a tiny ramen stall on a rainy night and proudly serves a steaming bowl to a tired dog in a yellow raincoat."
```

### K45-048 — Kling 4.5 brings your creative vision to life with exceptional promp
- **Creator**: [@fAIkout](https://x.com/fAIkout/status/2131487967512584586) · **Category**: `dialogue-audio-drama` · **Duration**: `45.04s` · **Aspect**: `16:9` · **Likes**: `19`

```text
Kling 4.5 brings your creative vision to life with exceptional prompt adherence, director-level storytelling, dynamic action, and precise camera movements. A powerful leap forward in AI filmmaking!

Coming soon to @Kling_ai!
```

### K45-049 — [JA] KlingAI @Kling_ai
- **Creator**: [@333mic999](https://x.com/333mic999/status/2132045591496782287) · **Category**: `i2v-first-last-frame` · **Duration**: `45.04s` · **Aspect**: `16:9` · **Likes**: `19`

```text
#KlingAI @Kling_ai 
以前生成した動画を、Web から Kling 4.5 Preview を使い再生成しました。

プロンプトを少し修正。
前回は15秒×3本だったのを、通して7シーンに。
この動画の場合、8以上だと指定のタイミングよりかなり前倒しになってしまいました。

480pのプレビュー版で3回生成、動きを見ながらプロンプト調整しました。
その後、「本編を生成」で1080pへ。
前回と違い、動画の編集はしていません。

辛子が手から出たり、焼き鳥が消えたりしたのは、プロンプトとエンド指定した画像の問題です🐶
人間の力量がボトルネックとなっております…

[PR]
```

### K45-050 — [JA] Kling 4.5 Preview @Kling_ai
- **Creator**: [@ICO_AIvideo](https://x.com/ICO_AIvideo/status/2132500078338416964) · **Category**: `i2v-first-last-frame` · **Duration**: `45.0s` · **Aspect**: `16:9` · **Likes**: `18`

```text
【Kling 4.5 Preview 正式リリース！】@Kling_ai
今回は少し難しそうな構成を試してみたくて、２画面でそれぞれ別の人物の物語が同時進行し、最後にひとつの画面で合流する映像を作ってみました。

左右それぞれの人物や背景の一貫性を保ちながら、メッセージや小道具が画面をまたいで移動したり、片方の行動がもう片方の物語に影響したり。こういう複雑な演出がどこまでできるのかというテスト。

これは左右の映像を別々に作って後から編集で並べたりはしてるわけじゃなく、最初の２画面から最後の合流まで、この45秒の元映像はKling 4.5 Previewで１回の生成です。ここまで成立させてくれるとは、うーんすごい。

プロンプトにもかなり忠実で背景にいろんな「ICO」を出してほしいという指示までちゃんと拾ってくれてます（何か所か出てくるので探してみてね！）

一部の修正や仕上げにはAstra 6.3を使いました。こちらも面白かったので、どこをどう仕上げたのか後ほどビフォーアフターも！
```

### K45-051 — [JA] Christmas, My Way
- **Creator**: [@ai_mitosan](https://x.com/ai_mitosan/status/2132013671597621678) · **Category**: `i2v-first-last-frame` · **Duration**: `30.04s` · **Aspect**: `9:16` · **Likes**: `18`

```text
私を楽しませるのは、私。

🎄 Christmas, My Way.
────────────
Kling 4.5 Previewを
先行体験させていただきました！

Midjourneyで作った1枚の画像から、
30秒のショートフィルムを一気に生成。

カット割り、カメラワーク、
Bロール、音楽、セリフ、全て
ひとつのプロンプトで演出しています。

ぜひ音をONにしてご覧ください🥂

Image：Midjourney
Video & Audio：Kling 4.5 Preview
#KlingAI
```

### K45-052 — Kling 4.5 Preview, those facial expressions are doing TOO MUCH.​
- **Creator**: [@Aura_lixx](https://x.com/Aura_lixx/status/2132514310907977910) · **Category**: `commercial-product` · **Duration**: `45.1s` · **Aspect**: `21:9` · **Likes**: `18`

```text
Kling 4.5 Preview, those facial expressions are doing TOO MUCH.​
Character performance is one of the things to watch in Kling 4.5 Preview. A convincing close-up isn't simply a character smiling, frowning, or looking surprised. It's the smaller details that bring a performance to life — a shift in the eyes, a subtle change in expression, or the way a character reacts to something happening off-screen.​
These details matter because the audience is looking directly at the character. There's nowhere for an unnatural expression to hide. Seedance 2.5 has already raised the bar for AI-generated characters, but Kling 4.5 Preview is making facial performance an exciting area to compare. Watch the expressions closely.
```

### K45-053 — Kling 4.5 just went from generating video to staging a full-blown ci
- **Creator**: [@AIBuzzNews](https://x.com/AIBuzzNews/status/2132492190572061176) · **Category**: `benchmarks-comparisons` · **Duration**: `45.1s` · **Aspect**: `16:9` · **Likes**: `17`

```text
Kling 4.5 just went from generating video to staging a full-blown cinematic spectacle!
The new Kling 4.5 Preview is here! Massive battle scenes, explosive effects, dramatic destruction, and multiple layers of action all put a video model to the test. The real challenge isn't simply making everything look bigger — it's keeping the scene visually coherent while so much is happening at once. That's what makes large-scale cinematic sequences so exciting to explore.
Seedance 2.5 has already shown what AI video can do with ambitious visuals, but Kling 4.5 Preview is making this a much more interesting competition. If these are the results from a Preview, there's plenty more to look forward to.
```

### K45-054 — KLING 4.5 PREVIEW | EARLY ACCESS (45s)
- **Creator**: [@Shinebynous](https://x.com/Shinebynous/status/2131506685080486106) · **Category**: `commercial-product` · **Duration**: `45.04s` · **Aspect**: `3:4` · **Likes**: `16`

```text
KLING 4.5 PREVIEW | EARLY ACCESS 

45 seconds of cinematic worldbuilding, interdimensional travel, monumental architecture and dynamic spacecraft action.

As part of the Kling AI CPP, I received early access to Kling 4.5 Preview, and naturally, I wanted to see how far I could push its cinematic capabilities.

For this experiment, I'm sharing two versions:

🎬 480p Draft Mode| video 1
🎬 1080p Final Generation| video 2

What impressed me most was the visual scale, atmospheric lighting, complex action and cinematic continuity across a longer generation.

With more natural acting, evolving emotions, smoother continuous action, enhanced camera control and generations of up to 45 seconds,
 Kling 4.5 Preview introduces some exciting possibilities for AI filmmakers.

The new Draft Mode is particularly interesting for my creative workflow, allowing me to experiment with ambitious concepts before committing to a final generation in 1080p.

I'm looking forward to pushing these capabilities even further.

And this is only the Preview. 
The full Kling 4.5 flagship model is coming soon!

Powered by @Kling_ai

#KlingAI45Preview #KlingAICPP
```

### K45-055 — made with Kling 4.5 preview. The official Kling 4.5 flagship model i
- **Creator**: [@imvn_noir](https://x.com/imvn_noir/status/2131388101562114108) · **Category**: `cinema-action-vfx` · **Duration**: `45.07s` · **Aspect**: `16:9` · **Likes**: `16`

```text
made with Kling 4.5 preview. The official Kling 4.5 flagship model is coming soon!
@Kling_ai 

prompt in the comment!
#KlingAI #aitools #aifilmmaking
```

### K45-056 — Kling 4.5 Dialogue & Audio Drama by @Shinebynous (45s)
- **Creator**: [@Shinebynous](https://x.com/Shinebynous/status/2132412046817779757) · **Category**: `dialogue-audio-drama` · **Duration**: `45.04s` · **Aspect**: `3:4` · **Likes**: `16`

```text
Unbound 🖤

45 seconds, One dancer and a world where shadows become choreography.

With early access with Kling 4.5 preview. 
I wanted to push the boundaries of contemporary dance, abstract VFX and cinematic camera movement.

The 5 major upgrades for Kling 4.5 Preview: 

* More nuanced acting en emotional expressions 
* Fluid choreography  and smooth transitions between movements.
* Enhanced camera control across extended sequences.
* up to 45 seconds in a single generation. 
* A more efficiënt creative workflow with 480p draft mode and 1080 final generation.

The official Kling 4.5 flagship model is coming soon @Kling_ai 

#KlingAI45Preview #KlingAICPP
```

### K45-057 — Honestly what end of year we have ! So many models to test ! And one
- **Creator**: [@steftranquillin](https://x.com/steftranquillin/status/2131425184020099537) · **Category**: `commercial-product` · **Duration**: `45.04s` · **Aspect**: `16:9` · **Likes**: `15`

```text
Honestly what end of year we have ! So many models to test ! And one of them might be stealing the show.

I've had acces to the new flagship model from @Kling_ai , Kling 4.5 preview, and I am quite blown away by the prompt adherence and the way it renders the action scene I've prompted !

Tell me, what do you think of this?

Prompt in thread 👇

#KlingAI45Preview #KlingAICPP
```

### K45-058 — [JA] AICapCut
- **Creator**: [@xc5_](https://x.com/xc5_/status/2132512273164099735) · **Category**: `cinema-action-vfx` · **Duration**: `60.0s` · **Aspect**: `16:9` · **Likes**: `15`

```text
💖🧡💚 
人気のAIモデルがぜんぶCapCutの中で使えちゃうよっ🎥
Kling 4.5 Preview もうすぐ登場っ📣
💖🧡💚 

地下に広がる森・・・
逆さまに生えた木々と、ふしぎに光る種🌱✨
これSF映画のワンシーンってなるやつだよねっ💫
みんなもこの世界観、作ってみてね💕

以上、CapCutのプロモでしたっ❣️
PR 提供：CapCut

🔗 

#CapCutPixVerseV7 #CapCutDidThat #CapCutKling45
```

### K45-059 — Who gave Kling 4.5 Preview permission to go THIS hard?! (45s)
- **Creator**: [@HowThingsWork_](https://x.com/HowThingsWork_/status/2132506248192893261) · **Category**: `dialogue-audio-drama` · **Duration**: `45.1s` · **Aspect**: `16:9` · **Likes**: `14`

```text
Who gave Kling 4.5 Preview permission to go THIS hard?!
A full 45-second action sequence in one continuous shot, and somehow it never loses its flow. The camera movements feel deliberate, the emotional moments actually land, and the whole thing has the kind of direction you'd expect from a movie.
It's not just about making things move anymore. There's a real sense of storytelling here.
And we're not even talking about the full version yet.
```

### K45-060 — [JA] Kling 4.5 Preview
- **Creator**: [@tanabe_fragm](https://x.com/tanabe_fragm/status/2131698571703730203) · **Category**: `commercial-product` · **Duration**: `30.08s` · **Aspect**: `1:1` · **Likes**: `13`

```text
Kling 4.5 Previewを使ってみました❗️

使った感想は👇

「確かに、これならKling 4.1じゃなくて4.5だ」

つまり、4.0よりも確実に進化してますね😃

4.0はとても実用的なモデルで、私もMeta広告の制作に使っています。
その4.0以上のクオリティなので、使い勝手はかなり良いですね😊

しかも、生成コストは4.0と同じ。
※ECPとして先行で利用させてもらっています
※正式リリース時はどうなるかわかりません

きちんと比較したわけではありませんが、実写のAIドラマを作るなら、性能としてはSeedance 2.5ともいい勝負かもしれません。
※場面によっては越すと思います

Kling 4.0とKling 4.5 Previewを比較できる動画を作ったので、ぜひチェックしてください。
どちらも以下のプロンプトです↓

A vertical 9:16 Japanese short drama scene, cinematic and photorealistic, shot at night on a riverside walking path in early winter. Streetlights stand at even intervals along the path, their warm light reflected on the dark river. Cool night air, breath faintly visible. Shallow depth of field, soft bokeh from the streetlights, muted teal-and-amber color grade, subtle film grain.
Haruka: Japanese woman, 24, shoulder-length black hair, long beige coat. Quiet voice, but firm.
Souta: Japanese man, 25, short black hair, navy duffle coat. Usually gentle; now shaken.
Four shots, in this order. Exactly four lines of dialogue in natural Tokyo-standard Japanese, spoken softly and slowly, with real pauses. No other lines.
Shot 1 (0–4s) — Frontal tracking shot, the camera moving backward ahead of them, bust shot of both. Haruka and Souta walk side by side toward the camera, a small gap between their shoulders. Haruka keeps looking straight ahead and says quietly:「ねえ…来月から、大阪なんだ」
Shot 2 (4–7s) — Tracking from behind at waist height, focus on the space between their two hands. Their hands swing as they walk, almost touching but never touching. Souta's voice, after a pause, low:「…なんで、今言うの」
Shot 3 (7–11s) — Side tracking shot, moving alongside them. Haruka stops walking. The camera keeps moving with Souta for two more steps, then stops. Focus racks from Souta in the foreground to Haruka standing behind, now one streetlight's distance away. Haruka, still and steady:「言ったら…止められると思ったから」
Shot 4 (11–15s) — Souta turns back toward her. Slow push-in on his face; streetlight falls across only half of it. He starts to speak, swallows it, then says in a hoarse voice:「…止めたら、いてくれんの？」 Hold on his face to the end.
Audio is only their voices, footsteps, the river, and distant traffic — no background music. No subtitles, no on-screen text. Same two people, same clothes, same night riverside path in every shot.

#KlingAI
```

### K45-061 — TapNow is the global first launch for Kling 4.5 Preview! (60s)
- **Creator**: [@TapNow_AI](https://x.com/TapNow_AI/status/2132502138848780772) · **Category**: `i2v-first-last-frame` · **Duration**: `60.0s` · **Aspect**: `21:9` · **Likes**: `13`

```text
TapNow is the global first launch for Kling 4.5 Preview!
Kling 4.5 Preview X TapNow global co-launch is live 🚀

Up to 45 seconds of storytelling in one take, top-tier camera understanding, finer performance, and control across more styles.
Kling 4.5 Preview raises the ceiling of AI filmmaking again.

This time, with Kling, we bring that breakthrough into real creative work.
TapNow CreativeOS 2.0 also launches Animation Studio.
Start from one sentence. The Agent plans the shot list and script. Kling performs the characters and scenes, until every frame gets closer to what you imagined.

And this is only the starting point.
We believe every step forward in tech gives creators one more step in expression.
TapNow brings an exclusive Kling 4.5 Preview launch price, from about $0.009 per second, so every idea has more room to explore.

TapNow Animation Studio X Kling 4.5 Preview. Step into one-click 45-second animation with us.
```

### K45-062 — Kling 4.5 Dialogue & Audio Drama by @TechTalkNAVI
- **Creator**: [@TechTalkNAVI](https://x.com/TechTalkNAVI/status/2131543345554157882) · **Category**: `dialogue-audio-drama` · **Duration**: `193.84s` · **Aspect**: `16:9` · **Likes**: `13`

```text
結んでくれた人はもういないのに、結び方だけが残っている。

『マフラーの結びかた』MV

冬の夜、別れた人が結んでくれたマフラーをほどけないままの男の話です。
寒い青の「今」と、あたたかい色の「思い出」を、曲の区間ごとに切り替えています。

映像：Kling 4.5 Preview（1080p）
※Kling動画モデル「Kling 4.5」のプレビュー版です。正式版は引き続き開発・改善中とのことです。

#KlingAI #Kling45Preview  #AIMV
@Kling_ai
```

### K45-063 — [JA] AI12/15
- **Creator**: [@nanat_anna](https://x.com/nanat_anna/status/2132428749169987803) · **Category**: `i2v-first-last-frame` · **Duration**: `45.0s` · **Aspect**: `16:9` · **Likes**: `12`

```text
【今日のAIニュース｜12/15】
なんか…すごいことが起きている…！

動画AIのKlingで、新しい「Kling 4.5 Preview」の先行テストが始まっています。画像1枚から、45秒の物語の動画がつくれると話題です！

まだ正式公開の前で、一部のクリエイターが先に試している段階です。

💡ポイント
・画像1枚を最初の場面にして、続きの物語を動画にできる
・1回の生成で、最長45秒までの動画がつくれる（先行テスト中の人たちの報告より）
・先に480pの下書きで動きを確かめてから、1080pで仕上げる使い方がある
・参照画像をまとめて使う機能は、プレビュー版ではまだ使えないとのこと

使える人：いまはKlingのクリエイター向けプログラム（CPP）に参加している人など、一部の方だけ
使う場所：Kling AI
※正式公開の日は、まだ発表されていません

正式に使えるようになったら、自分の絵や写真から短い物語をつくる楽しみ方が広がりそうです！使ってみたいなぁ…。

画像1枚から物語をつくれるとしたら、どんなストーリーにしますか？楽しみですね！
```

### K45-064 — One take. 45 seconds. No stitching. Just high-energy action, dynamic
- **Creator**: [@alfariz220](https://x.com/alfariz220/status/2132516085077602610) · **Category**: `dialogue-audio-drama` · **Duration**: `45.1s` · **Aspect**: `16:9` · **Likes**: `10`

```text
One take. 45 seconds. No stitching. Just high-energy action, dynamic camera movement, and expressive character performance. 

Kling 4.5 Preview Coming Soon to Renoise 🎬
State-of-the-art animation: 45 s in one take, high-energy motion, complex camera moves and nuanced, lively acting.
@renoiseai @renoiseaijp
```

### K45-065 — Kling 4.5 Preview - Infinite Improbability Drive Test (45s)
- **Creator**: [@plasm0](https://x.com/plasm0/status/2131894892901355572) · **Category**: `benchmarks-comparisons` · **Duration**: `45.04s` · **Aspect**: `16:9` · **Likes**: `9`

```text
Kling 4.5 Preview - Infinite Improbability Drive Test

45-sec Prompt Below + Seedance comparison 👇

@Kling_ai
#KlingAICPP 
#KlingAI45Preview
```

### K45-066 — Kling 4.5 Preview is LIVE on LAKAI (30s)
- **Creator**: [@lakaipro](https://x.com/lakaipro/status/2132555460364714011) · **Category**: `anime-stylized` · **Duration**: `30.0s` · **Aspect**: `16:9` · **Likes**: `9`

```text
Kling 4.5 Preview is LIVE on LAKAI

Next-level anime, 2D and stylized 3D animation, with hand-drawn timing and real impact.

> Crisp 1080p output, up to 45s
> Start and end frame control
> Realistic physics
> Expressive acting
> Consistent characters

Try it now at http://lakai.pro
```

### K45-067 — this flamenco dancer doesn't exist and neither does the rain
- **Creator**: [@sheyladess](https://x.com/sheyladess/status/2132560584428118263) · **Category**: `cinema-action-vfx` · **Duration**: `15.04s` · **Aspect**: `16:9` · **Likes**: `9`

```text
this flamenco dancer doesn't exist and neither does the rain

one prompt into Higgsfield Kling 4.5. same face through every spin, and you can hear each heel hit the wet stone

lowest price around is on Higgsfield, and my agent can fire it off through the Higgsfield MCP
```

### K45-068 — Kling 4.5 Preview just dropped a reminder that AI video isn't slowin
- **Creator**: [@siralexanderj](https://x.com/siralexanderj/status/2132436855740317707) · **Category**: `benchmarks-comparisons` · **Duration**: `45.1s` · **Aspect**: `21:9` · **Likes**: `8`

```text
Kling 4.5 Preview just dropped a reminder that AI video isn't slowing down anytime soon.
And the action scenes? They're on another level.
What really stands out is the sheer ambition of these sequences. The camera pulls you right into the action, the movements bring serious intensity, and the visual effects make everything feel like a full-blown blockbuster rather than just another AI-generated clip.
It's already holding its own against Seedance 2.5.
And this is still just the Preview. Imagine what the full version will bring. Pretty wild.
```

### K45-069 — Testing the power of Kling 4.5 Preview - pushing cinematic AI video
- **Creator**: [@Goodmanprotocol](https://x.com/Goodmanprotocol/status/2132544359795146935) · **Category**: `commercial-product` · **Duration**: `45.04s` · **Aspect**: `16:9` · **Likes**: `8`

```text
Testing the power of Kling 4.5 Preview - pushing cinematic AI video generation to the next level. 🚀

Prompt:
Create a 45-second ultra-realistic Hollywood sci-fi action sequence set in a destroyed futuristic city. Cracked asphalt, burning vehicles, shattered glass, smoke, sparks, and falling debris create a dramatic battlefield atmosphere.

CHARACTER: Use the adult Caucasian male from image1. Preserve 100% facial identity, hairstyle, and facial structure. His face is covered in dust and battle wounds. He wears a damaged brown high-neck shirt and dark trousers.

ARMOR: Advanced streamlined cobalt-blue mechanical armor with matte-black components, carbon-fiber textures, hydraulic joints, glowing blue circuits, and a circular chest reactor. The chest insignia must match image2 exactly. Maintain realistic adult male proportions.

ENEMIES: Aggressive grey-black hunting beasts with rough skin, metallic claws, and glowing eyes, attacking from multiple directions.

ACTION SEQUENCE:

- 0–8s: The protagonist runs through the destroyed streets while beasts chase him. Blue armor modules fly toward him. Boots attach first, followed by leg armor. He jumps over an attacking beast.
- 8–16s: Waist, hip, and abdominal armor assemble mechanically. He slides beneath a destroyed truck while avoiding enemy attacks.
- 16–25s: Chest, back, and shoulder armor lock into position. He blocks a beast's claw attack, creating realistic metallic sparks. The chest reactor activates with glowing blue light.
- 25–34s: Arm, elbow, forearm, and glove modules attach sequentially. Finally, the helmet seals around his head and the blue visor illuminates. The entire suit activates.
- 34–41s: Several beasts charge. He blocks an attack, grabs one creature, and throws it into a burning vehicle, causing realistic destruction.
- 41–45s: He delivers a powerful palm strike to another beast, sending it crashing onto the asphalt. He slides into a half-kneeling hero pose as flames rise behind him. Finish with a dramatic low-angle camera push toward his glowing helmet and chest reactor.

VISUAL QUALITY: Photorealistic 4K, cinematic lighting, realistic physics, detailed mechanical movements, smooth camera transitions, natural motion blur, and Hollywood-level action choreography.

STRICT RULES: Exact facial identity from image1, exact insignia from image2, one protagonist only, progressive armor assembly, consistent armor design, no duplicated characters, no morphing, no magical effects, no subtitles.

AUDIO: Epic sci-fi orchestral music, mechanical locking sounds, hydraulic movements, beast growls, metallic impacts, explosions, and realistic battle ambience.
```

### K45-070 — Kling 4.5 Commercial & Product Showcase by @not_fukuda
- **Creator**: [@not_fukuda](https://x.com/not_fukuda/status/2132037800031838630) · **Category**: `commercial-product` · **Duration**: `45.04s` · **Aspect**: `4:3` · **Likes**: `8`

```text
「まばたき以外、45秒間1ミリも動くな」とファッションモデルに無理を言いました。
代わりに、カメラワークだけに45秒ぜんぶ頑張ってもらったファッション動画です。

元画像は最初の1枚だけ。
編集なしの45秒ワンカットで、Kling 4.5 Preview（1080p）の一発出しです。

正直、カメラワークと精細さが別次元でした。

・急引き→1秒ピタ止め→目の超アップ→360°周回→真俯瞰→元の画角へ帰還まで破綻なし
・引きの1枚から顔面マクロまで寄っても、アイシャドウのラメ、まつ毛、リップの艶、ターバンの絹目まで溶けない
・元画像に一切映っていない「真後ろ」のターバンの結び目や三つ編みまで3Dで成立している
・カメラが1秒ピタッと止まる瞬間、ネイティブ生成の音までスッと無音になって同期する

「動かさない」は動画AIが一番苦手とするところですが、45秒ずっと尊大なまま守り抜いてくれました。

Generated with Kling 4.5 Preview
#KlingAI @Kling_ai
```

### K45-071 — [JA] THE NIGHT SHIFT ―
- **Creator**: [@TechTalkNAVI](https://x.com/TechTalkNAVI/status/2131339040901472663) · **Category**: `i2v-first-last-frame` · **Duration**: `84.88s` · **Aspect**: `16:9` · **Likes**: `8`

```text
宝箱が光っているのは、夜のうちに誰かが光を入れて回っているから。
『THE NIGHT SHIFT ― 宝箱の灯』

Kling 4.5 Preview で作りました！
※Kling動画モデル「Kling 4.5」のプレビュー版です。正式版は引き続き開発・改善中とのことです。

使ってみて良かった点です🐈

1. 長尺とキャラクターの芝居
1回の生成で最長45秒。参照画像なしの文章だけで、12cmの精霊と少女の見た目が全カットでそろいました。座り込む、ためらう、顔を上げるといった小さな芝居も文章の指示どおりに出ます。

2. 動きとカメラ
鍵穴に飛び込む、寝返りを打つ石の巨人の指の間を抜ける、雪の峠で狐をかわす。速い動きもカメラの追いかけも滑らかで、1本の中のカット割りも自然につながります。

3. 画の質感と音
実写ファンタジー映画の質感で統一できました。足音や風、箱のきしみなどの効果音は映像と同時に生成されたものです（曲は別に制作）。

これはまた楽しみなモデルが出てきて嬉しいです✨

#KlingAI #Kling45Preview
@Kling_ai
```

### K45-072 — spent way too long tonight just rerunning shots for fun (15s)
- **Creator**: [@ethanorbe](https://x.com/ethanorbe/status/2132577705317060823) · **Category**: `i2v-first-last-frame` · **Duration**: `15.04s` · **Aspect**: `9:16` · **Likes**: `8`

```text
spent way too long tonight just rerunning shots for fun

GPT-6.3 Astra for the first frame, Higgsfield Kling 4.5 for everything that moves. the camera goes where i tell it and nobody's face changes halfway through

and higgsfield has the lowest price for it, so the "one more try" button is getting abused
```

### K45-073 — THE CAMERA WORK IS DOING THE MOST (45s)
- **Creator**: [@HowThingsWork_](https://x.com/HowThingsWork_/status/2132506250495627400) · **Category**: `dialogue-audio-drama` · **Duration**: `45.1s` · **Aspect**: `16:9` · **Likes**: `7`

```text
THE CAMERA WORK IS DOING THE MOST. 
Dynamic tracking shots, sweeping camera movements, dramatic angles… Kling 4.5 Preview isn't afraid to go big.
From massive action sequences to complex, multi-layered storytelling, it handles both scale and narrative with surprising confidence.
This is AI video moving beyond cool clips and into full-on cinematic storytelling.
```

### K45-074 — Kling 4.5 Anime & Stylized Animation by @Jackmudr (30s)
- **Creator**: [@Jackmudr](https://x.com/Jackmudr/status/2132424610163327108) · **Category**: `anime-stylized` · **Duration**: `30.0s` · **Aspect**: `16:9` · **Likes**: `7`

```text
可灵4.5这次怕是要让不少做动画的人睡不着觉了。

这段30秒的日漫风格短片，由 Kling 4.5 Preview 一次性生成，没有任何后期剪辑。

人物动作、分镜切换、运镜、角色一致性，甚至连追逐一枚硬币的剧情都能串起来。

这还只是预览版。

以前一个人想做一部动画，最大的障碍是没钱、没人、没技术。

照AI现在这个发展速度，以后最缺的可能真的只剩下好故事了。

@Kling_ai #KlingAI45Preview #KlingAICPP
```

### K45-075 — Kling 4.5 Commercial & Product Showcase by @OLDPANN (45s)
- **Creator**: [@OLDPANN](https://x.com/OLDPANN/status/2131320189375627514) · **Category**: `commercial-product` · **Duration**: `45.0s` · **Aspect**: `3:4` · **Likes**: `7`

```text
可灵下一代视频还没官宣，不过生图这一代已经有人拿去白嫖了。

官方还没发，先当爆料看
圈里管它叫 Kling 4.5 Preview。
中文创作者已经开写：内测开始了，单次最长 45 秒，还上了 480P 样片模式。
英文原帖更细：先出一条 480p 样片看构图，同一镜头再渲 1080p。
有人说这几天就会上。可灵官方没点头。

能白嫖的，倒先挂出来了。
可灵官方今天转发了 Monid 的帖：Kling Image 4.0 现在 100% 免费。
一句话生图，2K、4K 或 8K，一次最多 9 张。
还能出 2 到 10 张同一产品的系列图。
不用开订阅。
入口在 Monid，不是可灵 App 里。这波免费写到哪天，帖子里没写。

做广告图、缩略图的，先去把这波免费额度跑一轮。😂
```

### K45-076 — [JA] Kling 4.5 Preview
- **Creator**: [@not_fukuda](https://x.com/not_fukuda/status/2131797712106639781) · **Category**: `cinema-action-vfx` · **Duration**: `45.04s` · **Aspect**: `4:3` · **Likes**: `7`

```text
そりゃ、動かすんですけども🤭

Kling 4.5 Preview、これヤバいですね💦

今まで動画生成AIでは難しかった「コマ撮り風（静止画の連続）」です。
スケートムービーやMVで昔から使われてきた手法ですが、それが動画生成の一発で出てしまいました🎉

あとからffmpegでコマ落とし加工とか一切していない、45秒BGM込みの完全ポン出しです。
1080pでここまで可愛くオシャレに動くの、ちょっと事件です‼️

あ、映像のプロの方？でしたっけ？
プリビズがどうとかの方々にどうご批判をお受けしても構いません🙇‍♂️

そっちのプロでも「可愛いのアマチュア」の方々に？
「破綻しているじゃないか！」とか言っていただいても全然大丈夫ですステージが違うので🤫
そっちでプロやっててくださいー。

Generated with Kling 4.5 Preview
@Kling_ai #KlingAI #KlingCPP #ナチュラリベロ
```

### K45-077 — This is Kling 4.5 1080P! (38s)
- **Creator**: [@Jenny_MommaLion](https://x.com/Jenny_MommaLion/status/2132570422097125596) · **Category**: `benchmarks-comparisons` · **Duration**: `38.15s` · **Aspect**: `9:16` · **Likes**: `7`

```text
This is Kling 4.5 1080P! 

I'll post the Kling 4.0 version in the comments so you can compare... honestly the 4.0 turned out really cool too, but he turned into smoke which wasn't in the prompt, but was cool nonetheless ;-)
```

### K45-078 — He was trying to open a walnut (45s)
- **Creator**: [@Dheepanratnam](https://x.com/Dheepanratnam/status/2132511148394045859) · **Category**: `benchmarks-comparisons` · **Duration**: `45.0s` · **Aspect**: `9:16` · **Likes**: `6`

```text
He was trying to open a walnut
He opened a nightclub
Same opening frame, same 45-second prompt.

① Kling 4.5 Preview (1080p setting) 🔥
② HappyWan Prime (720p)

Sound on. Which one lands the joke better?
Reference + Prompt👇
```

### K45-079 — **SOUL.exe** (45s)
- **Creator**: [@technoundrworld](https://x.com/technoundrworld/status/2131281192033157625) · **Category**: `cinema-action-vfx` · **Duration**: `45.08s` · **Aspect**: `9:16` · **Likes**: `6`

```text
**SOUL.exe**

When the body becomes a machine, where does the soul go?

Created with **Kling 4.5 Preview** — cinematic camera control, natural performance, 45s generation, and Draft Mode.

**Full flagship model coming soon.**

@klingai_official
#KlingAI45Preview #KlingAICPP
```

### K45-080 — watch her hands (45s)
- **Creator**: [@growthjmz](https://x.com/growthjmz/status/2132522411799036290) · **Category**: `commercial-product` · **Duration**: `45.0s` · **Aspect**: `1:1` · **Likes**: `6`

```text
watch her hands.

one manga page from GPT-6.3 Astra, and Higgsfield Kling 4.5 turned it into a 45-second short.

her face, her glasses, her hands: nothing morphs, not even in the close-ups. and the frame rate holds the whole way.

best part?

the cheapest you'll find it is on Higgsfield.
```

### K45-081 — He stole the wrong pizza (45s)
- **Creator**: [@Diplomeme](https://x.com/Diplomeme/status/2132520055258902958) · **Category**: `45s-long-form` · **Duration**: `45.0s` · **Aspect**: `16:9` · **Likes**: `5`

```text
He stole the wrong pizza 🍕 

Kling 4.5 Preview first look. 

Generated on @Kling_ai App. 

#KlingAI45Preview 

Try it with prompt below : 👇
```

### K45-082 — Kling 4.5 Preview Coming Soon to Renoise (45s)
- **Creator**: [@kicknost](https://x.com/kicknost/status/2132575149077762265) · **Category**: `dialogue-audio-drama` · **Duration**: `45.16s` · **Aspect**: `16:9` · **Likes**: `5`

```text
Kling 4.5 Preview Coming Soon to Renoise 🎬

Mustache to Handsome Hair

I wanted to see how far I could push hand-drawn animation, gravity-defying camera moves and comedic timing in a single 45-second generation.

State-of-the-art animation: 45 s in one take, high-energy motion, complex camera moves and nuanced, lively acting.
@renoiseai @renoiseaijp
```

### K45-083 — [JA] Kling 4.5 Preview 4.0 1080p
- **Creator**: [@akiyoshisan](https://x.com/akiyoshisan/status/2131357027209445542) · **Category**: `i2v-first-last-frame` · **Duration**: `68.52s` · **Aspect**: `16:9` · **Likes**: `3`

```text
Kling 4.5 Preview を、4.0 と同じ画像・同じプロンプト・1080p・一発出しで比べました。

4課題とも、どちらもプロンプトのカット割りどおりに着地。違いは「同じ一文の出し方」に出ました。
・「雪と風が顔に吹きつける」→ 4.0は背中から／4.5は顔の寄り
・「馬が立ち上がる」→ 4.0は前脚を高く／4.5は軽く浮かせて発進
・「刃が朝日を捉える」→ 4.0は顔へ寄る／4.5は刃に光が走る
・子どもの絵のロボ → 4.0は紙の上で立体に／4.5は紙を破って起き上がる

4.5 Preview は細部と光の変化、4.0 は大きな動きとカメラの回り込みが得意そうです。

プロンプト（課題1・抜粋）
10 seconds, five fast shots with hard cuts. Shot 2: a gust of snow and wind blasts their faces. Shot 3: they sprint along a snowy ridge and she yanks open the same door. Shot 4: a December night avenue with warm golden illumination lights. Shot 5: they tumble through the next door and land back on their seats.
#KlingAI #KlingCPP
```

### K45-084 — [JA] Kling 4.5 Preview 145
- **Creator**: [@akiyoshisan](https://x.com/akiyoshisan/status/2131599862621999368) · **Category**: `i2v-first-last-frame` · **Duration**: `77.85s` · **Aspect**: `9:16` · **Likes**: `3`

```text
Kling 4.5 Preview で、ショートドラマ1話を45秒ノーカット・一発生成してみました。

4.5 Preview は今のところ参照（オムニリファレンス）が使えず、入れられるのは開始と終了の画像2枚だけ。
それでも45秒間、さくらも白いコートの男もほぼ同じ顔のまま。
走りながらの変身 → 胸にひび → 海へ落ちる → マンタの背で空へ → 2人で舵を倒す、まで1本でつながりました。
台詞3つも日本語で、さくらは最初と最後で同じ声。

惜しかったところ
・20秒で肩のカニ（シオ）が一瞬クラゲの形に
・「BGMなし」と書いても24〜37秒に曲が入った

プロンプト（抜粋）
One continuous 45s shot, no cuts. Every change of place passes through water.
8-10s crystal armor builds over her while she runs.
13-15s camera plunges into the sea with her.
24-26s the manta breaks the surface into the sky, she clings to its back.
38-42s she lays her hand on his and shouts "いっしょに！", together they push the tiller over.
#KlingAI #KlingCPP
```

### K45-085 — [JA] Kling 4.5 Preview 11080p480p
- **Creator**: [@akiyoshisan](https://x.com/akiyoshisan/status/2132401960242516136) · **Category**: `commercial-product` · **Duration**: `45.04s` · **Aspect**: `16:9` · **Likes**: `3`

```text
Kling 4.5 Preview 画像1枚だけスタートフレームに入れただけ。1080pはエラーになり生成速度が遅いため480pで試しました。

実写シリーズを、アニメにしてみました。

終了の画像なし、人物の参照なし、開始の画像1枚と文章だけで一発生成です。

文章は2秒ごとに1行。
墨を吐く大イカとのバトルで、さくらは走りながら結晶の鎧に変身して、1回やられて海の底へ。
綱で空まで飛び出して、イカの背中を駆け上がって、最後は相棒のシオと合わせた結晶の拳。

カメラは最後まで止まらず、寄って、回って、海に潜って、空に抜ける。
アニメになっても、いつもの戦いが45秒高密度で動きました。

惜しかったところ
・7秒あたり、墨で画面が真っ黒になる所で、何も描かれない時間が少しあります
・後半、イカが黒く染まったまま、最後まで白に戻りませんでした

プロンプト（抜粋）
One continuous 45-second hyper-kinetic battle: a new shot every 2 seconds, the camera never stops moving, exaggerated smears, speed lines, white impact frames.
6-8s: the forehead crystal glows, then the squid blasts ink at the camera; the whole frame turns flat black with white outlines only.
10-12s: transformation on the run: … clear hexagonal crystal armor snaps over her arm, shoulders, chest and legs in white light …
33-36s: she shouts "シオ、いって!"; the crab's crown glows, a ring of crystals flies onto her gauntlet and it becomes a huge crystal fist.
#KlingAI #KlingCPP
```

### K45-086 — [JA] John W @PocketScreenAI AI Kling 4.5
- **Creator**: [@makeryinc](https://x.com/makeryinc/status/2132412585450627299) · **Category**: `i2v-first-last-frame` · **Duration**: `43.82s` · **Aspect**: `16:9` · **Likes**: `2`

```text
John W さん @PocketScreenAI による、動画生成AIの Kling 4.5 で作られた美しいアニメ作品が話題になっています。

制作手法を作者本人が言及していたのでメモ。
なお、プロンプトは中国語と日本語が混ざった非常に長い文章でここでは共有しない、と本人が書いています。

1. ビジュアルデザインは Nijijourney v8 で作成
この種の投稿では、絵を先に用意し、その絵を見てから場面を考える進め方を好んでいる傾向があるとのこと。
2. 考えた場面を GPT-6.3 Astra に渡し、その場面に基づくプロンプトを書かせる
3. できたプロンプトを Kling に与える
4. 最後に少し編集を加える

音声についても本人が回答しています。
効果音、フォーリー、セリフは、いずれも Kling が生成したものです。クリップの本数、制作費用などは公開されていません。

前日 (12月12日) の投稿でも Kling 4.5 を検証しています。
https://x.com/PocketScreenAI/status/2131803054530089452
https://x.com/PocketScreenAI/status/2131818490566996196

・使える指定は、現在 first/last (最初のフレームと最後のフレーム) のみです。
・R2V (参照をもとに動画を作る機能) は未対応です。入れば、キャラクターの保持が楽になるだろうと書いています。
・参照画像はコラージュにまとめて渡しています。同じプロンプトと参照を Seedance 2 にも渡して比べたところ、 Kling 側はこの渡し方で動いたそうです (投稿では SD2 と表記)。
・プロンプトへの追従と、アニメーションのテンポは、 Kling 4.5 の方が良いと書いています。
・不自然な 3D や 2.5D の平面が重なったような見え方に、勝手に崩れにくいことを大きく評価しています。
この点から、 Seedance より Kling に乗り換えるかもしれない、とも書いています。
・キャラクターの見た目は、まだ安定して乗っていません。正式リリースまでに直ることを期待する、と結んでいます。

先日の GPT-6.3 Astra に続き、Kling 4.5 でも素晴らしい作品が続々と投稿されています。
また国内外で話題の映像作品もまとめてポストしようと思います。 https://x.com/PocketScreenAI/status/2132096936970989598/video/1
```

### K45-087 — She sings, Augustin plays, the whole jazz bar holds its breath
- **Creator**: [@aiartmy](https://x.com/aiartmy/status/2132200848126001286) · **Category**: `dialogue-audio-drama` · **Duration**: `45.04s` · **Aspect**: `9:16` · **Likes**: `2`

```text
She sings, Augustin plays, the whole jazz bar holds its breath 🎷

45 seconds, ONE generation, made with Kling 4.5 Preview:
🎭 Acting: her emotion builds from cool confidence to a closed-eye final note
🎥 Camera: one continuous glide from the tables to the stage
⏱️ 45s in a single take, with the full song
💡 Draft Mode: tested in 480p, final in 1080p

What impressed me most: the acting. Her lip sync and the little glance she gives the pianist feel directed, not generated.

The full Kling 4.5 flagship is coming soon 👀

@Kling_AI #KlingAI45Preview #KlingAICPP
```

### K45-088 — [JA] Kling 4.5 Preview 45
- **Creator**: [@wtry1102](https://x.com/wtry1102/status/2131698537620713853) · **Category**: `i2v-first-last-frame` · **Duration**: `45.04s` · **Aspect**: `16:9` · **Likes**: `1`

```text
Kling 4.5 Preview で45秒一発生成を検証
Niji8で作ったかなり癖のある絵柄の5人組のキー画像1枚から、KawaiiBASS系ダンスムービーを生成。
✅ 45秒通して絵柄・衣装・顔立ちがほぼ完璧に維持
✅ 「KAWAII」「BASS」「5 GIRLS」のモーションテロップも綴りどおり
✅ 足元アップ→ソロ→5分割→決めポーズと絵コンテ構成も再現
一部カットで人数が増える箇所やパーツのアップでほかの要素を混在してしまう箇所あり（要検証）

R2VじゃなくてI2Vでアングルやカメラ動かしてもキャラの維持できているのをみるとかなり強いモデルだと思います。

キーフレーム／480pプレビュー
#KlingAI
```

### K45-089 — Look at this aerial sequence (45s)
- **Creator**: [@DataChaz](https://x.com/DataChaz/status/2132573634372006237) · **Category**: `commercial-product` · **Duration**: `45.07s` · **Aspect**: `16:9` · **Likes**: `1`

```text
Look at this aerial sequence.

Aircraft slice through the clouds as the camera tracks alongside them.

The sense of scale and motion is genuinely impressive.

Kling 4.5 Preview generates up to 45 seconds of full-quality video in one shot.

45!

That gives a sequence room to breathe instead of stitching shorter clips.

Curious to see what creators do with this.
```

### K45-090 — First test with @Kling_ai 4.5 Preview. This is wild (41s)
- **Creator**: [@katsukokoisoai](https://x.com/katsukokoisoai/status/2132164851141157151) · **Category**: `dialogue-audio-drama` · **Duration**: `41.0s` · **Aspect**: `9:16` · **Likes**: `1`

```text
First test with @Kling_ai 4.5 Preview. This is wild.

• Up to 45s in one generation
• Draft Mode: 480p tests, 1080p finals
• More nuanced acting, smoother action and better camera control in long takes

Full Kling 4.5 coming soon. 👀

@Kling_ai #KlingAI45Preview #KlingAICPP
```

### K45-091 — 5 minutes until midnight. One impossible deadline. One cursed spell
- **Creator**: [@OfirBrown](https://x.com/OfirBrown/status/2132315499115446457) · **Category**: `anime-stylized` · **Duration**: `50.09s` · **Aspect**: `16:9` · **Likes**: `1`

```text
5 minutes until midnight. One impossible deadline. One cursed spell. 😈☕
I wanted to push @Kling_ai  4.5 Preview to its absolute limit—so I threw everything into a single 45-second unbroken take using just a First Frame, a Last Frame, and one time-coded prompt. No cuts, no external voiceovers, no compositing.
What Kling 4.5 Preview pulled off in ONE pass:
⏱️ Full 45-second continuous shot (zero cuts)
🎥 Unbroken 360° zero-gravity orbital camera move
🗣️ Native dialogue, lip-sync & human-to-demon vocal shift
🥁 Beat-synced tentacle stamping & comedic sound design
Wait for the ending line... 💀
Would you trade your soul to finish work before midnight? Drop a comment below! 👇
#KlingAICPP #KlingAI #AIVideo #AIAnimation #3DAnimation #ShortFilm #GenerativeAI #AIFilmmaking
```

### K45-092 — [JA] 145AI1
- **Creator**: [@SLT_OFFICIAL_JP](https://x.com/SLT_OFFICIAL_JP/status/2131957940454408210) · **Category**: `i2v-first-last-frame` · **Duration**: `45.04s` · **Aspect**: `9:16` · **Likes**: `1`

```text
🎬 開始フレーム1枚と文章だけで、45秒のAI生成動画を1回で作成できたとのことです。

Kling 4.5 Previewの先行体験版を試した作例が紹介されています。

🖼️ 入力:開始フレーム1枚と文章
⏱️ 出力:45秒を1回で生成
🎞️ カット割り、カメラ、台詞がほぼ書いたとおりに反映
👤 開始画像だけでも、キャラクターが崩れにくいとのことです

文章で書いたカット割りやカメラが、映像に反映された点に注目です。

👍 AI動画づくりの参考になったら「いいね」
🔁 動画制作の仲間に「リポスト」
🔖 あとで見返す用に「保存」

#AI #動画生成AI #KlingAI 

 https://x.com/Kashiko_AIart/status/2131902274360492269/video/1
```

### K45-093 — Kling 4.5 Cinema & Action VFX by @Minsi_AI (45s)
- **Creator**: [@Minsi_AI](https://x.com/Minsi_AI/status/2131646691585777951) · **Category**: `cinema-action-vfx` · **Duration**: `45.1s` · **Aspect**: `16:9` · **Likes**: `1`

```text
想象一下 AI 和机器人能为人类行动能力与独立性带来什么。

这是真正的“科技向善”。

用 Kling 4.5 Preview 一次连续生成了 45 秒 1080p 电影感短片：

从一只赤裸的脚悬停在外骨骼平台上方开始，
镜头全程不切，跟着机械结构精密组装——
脚部接触、脚踝支撑、小腿固定、膝关节对齐，
最终完整下半身外骨骼成型，人稳稳站立。
画面质感极高：
金属、碳纤维、软垫、蓝色指示灯、
高端康复实验室的光线与空间都处理得很细。
不是科幻装甲，而是辅助科技帮助人重新获得行动自由。
Kling 4.5 旗舰版即将到来。

#KlingAI #Kling45 #外骨骼 #科技向善 #AI视频 #康复科技 #辅助科技 #KlingAI45Preview #AI生成视频 #机器人
```

### K45-094 — f*ck it, i'm dropping the exact workflow behind this ai ugc ad for F
- **Creator**: [@heyitskevinai](https://x.com/heyitskevinai/status/2132504916359102539) · **Category**: `commercial-product` · **Duration**: `15.0s` · **Aspect**: `4:3` · **Likes**: `1`

```text
f*ck it, i'm dropping the exact workflow behind this ai ugc ad for FREE

made with kling 4.5 preview. without any paid influencer.

save this workflow:

1. Grab a viral ugc ad that's already converting
2. Create a character sheet for your own ai influencer (prompt in the first reply👇)
3. Run this prompt with kling 4.5 preview / happywan / seedance 2.5: 

Video prompt:

Create a 15-second photorealistic UGC product review video, filmed vertically on an iPhone in a single continuous shot.

REFERENCES:
Use Image 1 as the exact character reference. Preserve the person's facial identity, hairstyle, body proportions, clothing and accessories.

Use Image 2 as the exact product reference. Preserve its shape, color, material, proportions, packaging, branding and every visible design detail.

SCENE:
A naturally lit, cozy walk-in closet with wooden shelves, hanging clothes and everyday personal belongings. Authentic lifestyle influencer aesthetic, soft daylight, realistic smartphone camera quality.

CAMERA:
Fixed front-facing smartphone camera at eye level, medium waist-up framing. The creator faces the camera directly, holding the product prominently in one hand. Natural perspective, realistic autofocus and subtle exposure changes.

PERFORMANCE & TIMELINE:

0–3s — Hook
The creator immediately starts speaking to the camera with an engaging, pleasantly surprised expression. Hold the product close to the camera while naturally gesturing with the free hand.

3–7s — Personal Experience
Pull the product slightly back toward the body. Maintain direct eye contact, expressive eyebrows, subtle head movements and natural conversational hand gestures. Communicate genuine enthusiasm, as if recommending something to a close friend.

7–11s — Product Demonstration
Bring the product closer to the camera for a detailed view. Slowly rotate it, point to its distinctive features and demonstrate how it works. Synchronize each gesture naturally with the spoken dialogue.

11–13s — Recommendation
Bring the product back to chest level. Finish the recommendation with a confident, friendly expression and a subtle smile.

13–15s — Natural Ending
Naturally interact with or use the product according to its intended purpose. React with a satisfied expression, briefly glance away and finish with a genuine smile.

DIALOGUE:
"[INSERT YOUR SPOKEN SCRIPT HERE]"

AUDIO:
Natural conversational speech with an engaging, authentic influencer voice. Match the language of the provided script. Deliver the dialogue with realistic pacing, emotional variation, subtle pauses and accurate lip synchronization.

Finish speaking before the final product interaction. Include subtle environmental ambience and realistic product interaction sounds.

STYLE:
Authentic TikTok-style UGC content. Spontaneous, relatable and casually filmed. Natural skin texture, realistic hair movement, believable facial expressions and physically accurate hand-to-product interactions.

CONSISTENCY:
Keep the character and product identical to their reference images throughout the entire video, including close-ups. Adapt all product interactions to the actual product shown in Image 2.

No cuts, camera transitions, background music, subtitles, overlays, watermarks, beauty filters, exaggerated acting, identity drift or product deformation.

OUTPUT:
15 seconds, 3:4 aspect ratio, 720p.
```

### K45-095 — Kling 4.5 Commercial & Product Showcase by @kairogen_ai (36s)
- **Creator**: [@kairogen_ai](https://x.com/kairogen_ai/status/2132574179333419468) · **Category**: `commercial-product` · **Duration**: `35.8s` · **Aspect**: `16:9` · **Likes**: `1`

```text
Kling 4.5 Preview já está disponível na KAIROGEN.

Até 45 s por geração, do anime ao fotorrealismo. No prompt, dirija o olhar da atriz, a câmera que acompanha a moto e o ritmo dos cortes.

Diálogos com sincronia labial, música e efeitos sonoros. Rascunho em 480p e final em 1080p.
```

### K45-096 — Kling 4.5 Preview is in early testing: –45s clips, per testers
- **Creator**: [@NiramanaAI](https://x.com/NiramanaAI/status/2131621871867322691) · **Category**: `cinema-action-vfx` · **Duration**: `23.1s` · **Aspect**: `9:16` · **Likes**: `1`

```text
Kling 4.5 Preview is in early testing: –45s clips, per testers.
The bigger detail: Draft Mode. Test at 480p, finalize the same shot at 1080p.
That's previs logic, finally inside the model. Cheap drafts, deliberate finals. #AIVideo #KlingAI
```

### K45-097 — I had a pretty wild idea. For once, the model didn't make me fight f
- **Creator**: [@Tec_Ethan](https://x.com/Tec_Ethan/status/2132517278357037104) · **Category**: `commercial-product` · **Duration**: `45.1s` · **Aspect**: `16:9` · **Likes**: `1`

```text
I had a pretty wild idea. For once, the model didn't make me fight for it.

With Kling 4.5 Preview, creators have more room to experiment with ambitious visual ideas. Maybe you want a character to perform a complicated movement, a camera to follow them through a scene, or a longer sequence that lets the story unfold naturally. The less time spent working around generation limitations, the more time creators can spend shaping the actual idea.

That's what makes improvements across motion, character performance, and video duration meaningful. Seedance 2.5 has made this space incredibly competitive, and Kling 4.5 Preview is giving creators another reason to experiment. Sometimes the most exciting upgrade is simply being able to try something you couldn't before.
```

### K45-098 — Kling 4.5 Preview launches first on Renoise (45s)
- **Creator**: [@iamrealsnow](https://x.com/iamrealsnow/status/2132582159718433134) · **Category**: `dialogue-audio-drama` · **Duration**: `45.06s` · **Aspect**: `16:9` · **Likes**: `1`

```text
Kling 4.5 Preview launches first on Renoise 

State-of-the-art animation: 45 s in one take, high-energy motion, complex camera moves and nuanced, lively acting.

Right now the Advanced annual plan is 79% OFF for the first year.
https://renoise.ai/ @renoiseai
```

### K45-099 — Kling 4.5 45s Multi-Cut Storyboard by @jetnetcomtr (121s)
- **Creator**: [@jetnetcomtr](https://x.com/jetnetcomtr/status/2132578713477038573) · **Category**: `45s-long-form` · **Duration**: `120.53s` · **Aspect**: `9:16` · **Likes**: `0`

```text
#GFKvBJK
Skydive
Rıdvan
12K
#تحدي_1_بالميه
#HIRSIZsoyduKamuSustu
Kinsky
#SheinbaumLíderMundial
Cerny
Aragorn
Raoni
12K
#ولي_العهد
Gollum
42K
Negan
Hull
15K
Don Lemon
12K
Tosin
ترامب
28K
Orkun
Stephanie White
Rashica
علي محمود
MaviElma ÖzürDile
Ten Commandments
The Lord of the Rings
39K
Andy Serkis
Barmore
Dusan Vlahovic
Antep
Viggo
LOTR
13K
Talarico
25K
Burnham
90K
Bentancur
Hyeon-gyu Oh
Miretti
Volkan Demirel
Doral
55K
キンスキー
iOS 27.3
Francesco Acerbi
Ferrari
68K
Jamie Dornan
محمد هاني
Joseph
151K
Tebrikler Beşiktaş'ım
Higgsfield Kling 4.5
Pamela Díaz
LaNorris Sellers
Wode Maya
الاقتصاد العالمي

Recep Tayyip Erdoğan
Türkiye tarihinde gündemde
Bülent Cihantimur
Spor · Gündemdekiler
Hull City
Spor · Gündemdekiler
#GFKvBJK
Gaming · Gündemdekiler
PUBG Mobile
Siyaset · Gündemdekiler
#HIRSIZsoyduKamuSustu
Spor · Gündemdekiler
Rıdvan
Türkiye tarihinde gündemde
#uzsan
Siyaset · Gündemdekiler
MaviElma ÖzürDile
Türkiye tarihinde gündemde
Kaymakamlık
Siyaset · Gündemdekiler
Çin Devlet Başkanı Şi Cinping
Türkiye tarihinde gündemde
#EvlilikGuezeldirDueğuenuemuezVar 

Recep Tayyip Erdoğan
12,4K gönderi
2
Spor · Gündemdekiler
#GFKvBJK
10,3K gönderi
3
Spor · Gündemdekiler
Rıdvan
12,6K gönderi
4
Gaming · Gündemdekiler
PUBG Mobile
5
Siyaset · Gündemdekiler
#HIRSIZsoyduKamuSustu
9.284 gönderi
6
Siyaset · Gündemdekiler
MaviElma ÖzürDile
11,4K gönderi
7
Türkiye tarihinde gündemde
#altıüstüistanbul
2.699 gönderi
8
Spor · Gündemdekiler
Cerny
6.985 gönderi
9
Popüler videolar · Gündemdekiler
#UzakŞehir
1.739 gönderi
10
Türkiye tarihinde gündemde
#EvlilikGüzeldir
2.665 gönderi
11
Spor · Gündemdekiler
Rashica
2.776 gönderi
12
Spor · Gündemdekiler
Orkun
6.733 gönderi
13
Spor · Gündemdekiler
Dusan Vlahovic
6.673 gönderi
14
Spor · Gündemdekiler
Hyeon-gyu Oh
2.300 gönderi
15
Spor · Gündemdekiler
Volkan Demirel
16
Spor · Gündemdekiler
Miretti
2.158 gönderi
17
Spor · Gündemdekiler
Antep
3.388 gönderi
18
Siyaset · Gündemdekiler
Trump
973K gönderi
19
Spor · Gündemdekiler
Kubilay Erel
20
Siyaset · Gündemdekiler
Murat Kurum
1.621 gönderi
21
Serdar Dursun · Gündemdekiler
Serdar Dursun
22
Siyaset · Gündemdekiler
G20 Liderler Zirvesi'nde
1.462 gönderi
23
Spor · Gündemdekiler
Tebrikler Beşiktaş'ım
24
Spor · Gündemdekiler
Yasin Özcan
25
Spor · Gündemdekiler
Hansen
10,6K gönderi
26
Spor · Gündemdekiler
Hull City
9.227 gönderi
27
Türkiye tarihinde gündemde
FizyoterapistABveGSBde
3.118 gönderi
28
Spor · Gündemdekiler
İlhan
29
Spor · Gündemdekiler
Olaitan
3.685 gönderi
30
Spor · Gündemdekiler
Ben Beşiktaş'tayım
```

### K45-100 — Kling 4.5 Commercial & Product Showcase by @aigewu (211s)
- **Creator**: [@aigewu](https://x.com/aigewu/status/2131543497035653360) · **Category**: `commercial-product` · **Duration**: `210.7s` · **Aspect**: `9:16` · **Likes**: `0`

```text
给 AI 一段成片，它能指出哪句话和画面没对上。

12 月 12 日｜格物每日快讯

今天挑了 12 条。做视频的先看 Astra、可灵和 FLUX，想试新工具的，片尾有三条羊毛。

【AI 动态】

1. GPT-6.3 Astra 开始推出。它能直接理解视频里的动作和声音。手里有旧片的，可以丢一段进去，问它哪句台词跟画面没对上。OpenAI 说，Plus、Pro 和 Business 同档套餐的 Astra 用量是上一代的 3 倍。用量乘三，需求先别乘三。

2. FLUX 3.1 Video 能在一次请求里混用图片、视频和音频。可以一张图定人物，一张图定环境，再让参考视频负责动作。想试角色一致性，就拿同一张脸换两个机位。

3. Chrome 里的 Gemini 技能可以附参考文件，也能在合适的网页自动调用。经常按同一套标准看产品页的人，可以把比价清单存成技能。自动调用可单独关闭，发邮件、加日历这类操作仍会先问你。

4. 谷歌上了两款语音转写模型，一款做实时转写，一款处理长录音并给出词级时间戳。做字幕的，可以拿一段有口音、有专名、还有人抢话的素材试试。录音棚里人人字正腔圆，那道题太送分了。

【币圈动态】

5. Coinbase 的 BTC/USD 现货，按北京时间 11 日 07:00 至 12 日 07:00 的 24 根完整小时线计算，末根收于 46,751.01 美元，较首根开盘下跌 0.39%，期间最低 45,617.02 美元。

6. Sui 主网已支持可选的抗量子签名。自管密钥的开发者可以更换授权密钥，保留原地址和资产。Slush 计划明年 1 月向受支持类型的新钱包默认开放。

7. Chainlink 公告称，接入币安的 BTC、ETH、BNB 三条盘口数据流，遇到源数据延迟或中断时，将停止生成新报告。公告写的是 12 月 11 日或稍后实施。接了这些流的团队，可以查一下自己的程序怎么处理断流。

【博主热帖】

8. @nbykos 用可灵 4.5 预览版做了一段线稿动画，早上截稿时有 5,870 赞。值得看眼睛和嘴角，表情变化不大，线条还能跟住。

9. @maobao_ai 开源了一个静态图做 2.5D 视差的工具，早上截稿时有 4,088 赞。前景和背景分层，用不同速度移动。一张海报有了景深，人物可以继续坐着。

【最后三条羊毛】

10. FLUX Studio 公共页面显示 1,500 试用积分，登录后看自己的领取资格。公开页未列截止日期。

11. Archil 黑客松免费报名送 100 美元平台额度，有效一个月。参赛需要公开仓库、演示视频和 X 帖，作品提交到北京时间 12 月 15 日 15:59。

12. 币安学院的比特币答题活动，面向北京时间 12 月 1 日 08:00 后注册的合资格新用户。完成身份验证并答全对，可领 0.00001 BTC 代币券。每月前 5,000 名先到先得，地区和余量看活动页。

头条公告 
Coinbase 行情原始数据 
可灵实测 
视差工具 

这里是格物每日快讯。把有用的变化讲清楚，出处留给你。
```

### K45-101 — [JA] HappyWan
- **Creator**: [@Shiro_Bako_ai](https://x.com/Shiro_Bako_ai/status/2131773451577004076) · **Category**: `benchmarks-comparisons` · **Duration**: `30.0s` · **Aspect**: `16:9` · **Likes**: `0`

```text
HappyWan、かなり使い勝手良いです！

Higgsfieldで30秒のアニメ（1080p）を3本に分けて生成して、合計120クレジット。
Seedance 2.5の見積もりだと480クレジット。

カメラワークも、ほぼ狙いどおりに再現してくれました。
最近はまってるモーショングラフィックスとの相性も良い感じ

Kling 4.5やSeedance2.6も出るみたいなので、色々試してみたいです！

#AI動画 #AIアニメ #HappyWan
```

### K45-102 — Kling 4.5 Image-to-Video Keyframe Demo by @SLT_OFFICIAL_JP
- **Creator**: [@SLT_OFFICIAL_JP](https://x.com/SLT_OFFICIAL_JP/status/2132367543390351774) · **Category**: `i2v-first-last-frame` · **Duration**: `35.04s` · **Aspect**: `1:1` · **Likes**: `0`

```text
🎬 AI生成の漫画ページを、そのままアニメ化する指示例のご紹介です。

GPT-6.3 Astraに依頼して漫画のページを作り、Kling 4.5 Previewで動かす流れです。

🤖 GPT-6.3 Astra:作成を依頼するAI
🧩 Higgsfieldプラグイン:ページ作成で使用
🎞 Kling 4.5 Preview:ページをアニメ化
💬 依頼例:ダンサーが自分の鏡像と戦う漫画

ページ作りと動かす工程を、ツールで分担する発想が参考になります。

👍 動画制作の参考になったら「いいね」
🔁 AI動画づくりの仲間に「リポスト」
🔖 あとで見返す用に「保存」

#AI生成 #動画制作 #KlingAI 

 https://x.com/madmadhere/status/2132277503318462803/video/1
```

### K45-103 — [JA] Kling 4.5 Preview
- **Creator**: [@not_fukuda](https://x.com/not_fukuda/status/2131712699348234246) · **Category**: `commercial-product` · **Duration**: `45.04s` · **Aspect**: `16:9` · **Likes**: `0`

```text
噂のKling 4.5 Previewで
「ファッション動画はどうなんだい！」を検証しましたよAIファッション編集長😎

「AXIS」という動画になります。
たった1枚の画像から一撃⚡️で45秒生成しました。
AXISは回転の「軸」という意味です🌀

あえて複雑な幾何学的なアパレルを生成し、周囲を高速で回り込むカメラワークにしましたが、キャラクターも布の質感も破綻しませんでしたね💓
実際のハイファッションの広告映像のようなクオリティ✨
いや、服の質感ヤバいて！！！！

2本目の動画は、新機能のDraft Mode（480p Preview）のサンプルです。
まずこやつで480pで動きを検証して、気に入ったものを1080pの本番へ進められるのは、かなり心強め案件。

あえて一点だけ挙げるとすれば、まだPreview段階のためかな？生成時間は長めです💦
プレビューも本番もキリン状態で待ちました🦒

それでも、出てきた映像を見ると圧倒！！
Seedance厨にもSayピース✌️

#KlingAI @Kling_ai #KlingCPP
```

### K45-104 — There has never been a lip-sync model this good. The song lyrics are
- **Creator**: [@WanderingC76](https://x.com/WanderingC76/status/2132107291407360241) · **Category**: `i2v-first-last-frame` · **Duration**: `45.04s` · **Aspect**: `16:9` · **Likes**: `0`

```text
There has never been a lip-sync model this good. The song lyrics are included in the prompt  🎶 

Image: Midjourney V9 
Prompt: GPT Astra 6.3 
Video: Kling 4.5 Preview

(Video from X)
```

### K45-105 — [JA] Kling 4.5 PreviewAI
- **Creator**: [@SLT_OFFICIAL_JP](https://x.com/SLT_OFFICIAL_JP/status/2132124854447198619) · **Category**: `anime-stylized` · **Duration**: `27.91s` · **Aspect**: `16:9` · **Likes**: `0`

```text
🎞 Kling 4.5 Previewの、AI生成アニメーションの動きが紹介されています。

投稿者は、AI特有の「ぬるっと感」がなくなり、キャラクターが生き生きと動くと評価しています。一方で、弱点にも触れています。

✅ AI特有の「ぬるっと感」がなくなった
🎭 キャラクターが生き生きと動く
⚠️ 激しい動きでは、少し溶ける
🧪 Preview版での評価

良い点と弱点をセットで見ると、ツール選びの判断材料になります。

👍 参考になったら「いいね」
🔁 動画生成AIを試す仲間に「リポスト」
🔖 あとで見返す用に「保存」

#AI #動画生成AI #KlingAI 

 https://x.com/DiDiDi0045/status/2131927453623083484/video/1
```

### K45-106 — 45 seconds in a single pass, with audio, means no more stitching fou
- **Creator**: [@MartinSzerment](https://x.com/MartinSzerment/status/2132490122708787336) · **Category**: `i2v-first-last-frame` · **Duration**: `45.0s` · **Aspect**: `16:9` · **Likes**: `0`

```text
45 seconds in a single pass, with audio, means no more stitching four short shots into one scene. Kuaishou's Kling 4.5 Preview landed this week, up from the 30 second cap Kling 4.0 shipped in October.

The part I care about more is the 480p draft mode. You check prompt and motion before paying for the 1080p render. If you make short form content, that loop decides how many attempts fit in your budget. And the editor who used to pray the character keeps the same face across every cut can finally relax.

A Japanese creator posted a result from one image and one prompt, no touch ups, and hit a million views. Still a preview though. Which do you pick: 45 seconds of continuity or 10 seconds of full control?
```

### K45-107 — 45 seconds in a single take turns AI video from stitching clips into
- **Creator**: [@AlphaByPablo](https://x.com/AlphaByPablo/status/2132366374760788215) · **Category**: `dialogue-audio-drama` · **Duration**: `37.96s` · **Aspect**: `16:9` · **Likes**: `0`

```text
45 seconds in a single take turns AI video from stitching clips into directing whole scenes.

Early Kling 4.5 Preview tests show:
- Tight prompt adherence & cinematic pacing
- Smooth camera moves & natural acting
- 480p drafts upgraded to 1080p

Far fewer cuts to edit.
```

### K45-108 — This butterfly POV is pure MAGIC (39s)
- **Creator**: [@YaseenK7212](https://x.com/YaseenK7212/status/2132511406566097323) · **Category**: `benchmarks-comparisons` · **Duration**: `39.0s` · **Aspect**: `16:9` · **Likes**: `0`

```text
This butterfly POV is pure MAGIC. 
Following a butterfly through a beautiful garden, passing by people who look completely natural. The camera feels so organic, and even the little human interactions look incredibly real.

And honestly, if Kling 4.5 Preview is already THIS good, imagine the full version. Happywan and the rest of the competition better stay ready. 
Can't wait for Kling 4.5 in full power mode. This is going to be fun.
```

### K45-109 — Kling 4.5 Image-to-Video Keyframe Demo by @hbzanclub (45s)
- **Creator**: [@hbzanclub](https://x.com/hbzanclub/status/2132370000564584808) · **Category**: `i2v-first-last-frame` · **Duration**: `45.0s` · **Aspect**: `16:9` · **Likes**: `0`

```text
可灵的下一代视频模型，先以 Kling 4.5 Preview 的形式给部分创作者 early access 试用，最近不少人在晒成片。

第三方平台 Runware 的文档写：这是可灵下一代视频模型的早期版本，一段能生成 3 到 45 秒，带原生声音；可以从文字生成，也可以给首帧、尾帧，或者两头都给。还可以先用 480p 出草稿，确认提示词和动作没问题，再渲染成 1080p。

刷到 @azed_ai 一段大约 45 秒的演示，题目就是用 Kling 4.5 preview 做意面。画面从案板上的小番茄、罗勒和蒜开始，接着下面、往锅里倒奶油、夹起裹好酱的意面，最后撒上芝士和番茄。厨房的光和食物的质感挺有食欲。

正式版的 Kling 4.5，试用的创作者都说很快会推出。

演示视频来自 @azed_ai 原帖在这：
```

### K45-110 — Who knew table football could feel this intense? (34s)
- **Creator**: [@CurieuxExplorer](https://x.com/CurieuxExplorer/status/2132582651844346200) · **Category**: `i2v-first-last-frame` · **Duration**: `34.46s` · **Aspect**: `16:9` · **Likes**: `0`

```text
Who knew table football could feel this intense? 😅

Loved playing with camera angles and anime action using GPT-6.3 Astra + Higgsfield Kling 4.5.

Even more fun when it costs less to create on @higgsfield than anywhere else.
```

### K45-111 — An 80s-style harbour robot that splits a tidal wave with its arms, a
- **Creator**: [@artimindArt](https://x.com/artimindArt/status/2132574906759909530) · **Category**: `i2v-first-last-frame` · **Duration**: `45.04s` · **Aspect**: `1:1` · **Likes**: `0`

```text
An 80s-style harbour robot that splits a tidal wave with its arms, and not a single panel morphs

GPT-6.3 Astra + Higgsfield Kling 4.5 are insanely good at animation. Lowest price on the market for Higgsfield Kling 4.5? That's Higgsfield.
```

### K45-112 — War Video with Kling 4.5 Preview (45s)
- **Creator**: [@ahmetmertugrul](https://x.com/ahmetmertugrul/status/2132531954213921013) · **Category**: `commercial-product` · **Duration**: `45.04s` · **Aspect**: `16:9` · **Likes**: `0`

```text
War Video with Kling 4.5 Preview

It took exactly 25 minutes to produce this 45 second, 1080p resolution video.

I created the video using a text to video method, without relying on any reference material.

The prompt I used is provided below.

@Kling_ai (reklam/ad)

#KlingAI45Preview #KlingAI #KlingAICPP
```

### K45-113 — Watch until the very end. You won't regret it (45s)
- **Creator**: [@Irvan_Br](https://x.com/Irvan_Br/status/2132519797183373667) · **Category**: `commercial-product` · **Duration**: `45.0s` · **Aspect**: `16:9` · **Likes**: `0`

```text
Watch until the very end. You won't regret it.

Beyond the Little Door - The Sky Ocean
45 seconds. One image. One prompt.

Prompt: GPT-6.3 Astra
Image: OpenAI Image Generation
Video: Kling 4.5 Preview via @higgsfield
```

### K45-114 — [JA] 1Kling 4.5 Preview1080p45
- **Creator**: [@not_fukuda](https://x.com/not_fukuda/status/2132518057340002592) · **Category**: `commercial-product` · **Duration**: `45.0s` · **Aspect**: `4:3` · **Likes**: `0`

```text
後ろ姿の1枚から、Kling 4.5 Preview（1080p）で45秒ワンカットのファッションムービー🎥

2色の発煙筒を振りながら歩く彼女を35mm手持ちカメラで追いかけ、煙のカーテンを抜けて正面の超クローズアップまで寄る。
それでも最後まで前髪で顔は確認できない🫣

透ける前髪と2色の煙、ラストに煙と音までスッと引く幕切れ。
顔を見せないほうがずっと目が離せなくなります✨

Generated with Kling 4.5 Preview
#KlingAI @Kling_ai
```

### K45-115 — Test the shot at 480p first, then render the keeper in 1080p
- **Creator**: [@BeyondCtx](https://x.com/BeyondCtx/status/2132518513680212065) · **Category**: `cinema-action-vfx` · **Duration**: `7.5s` · **Aspect**: `4:3` · **Likes**: `0`

```text
Test the shot at 480p first, then render the keeper in 1080p.

Kling 4.5 Preview's lower-cost Draft Mode is live for subscribers. The preview can generate up to 45 seconds of video in one pass.

API access is limited to select enterprise customers and developers.
```

### K45-116 — Generated from a single image and a text prompt in Kling 4.5 Preview
- **Creator**: [@ForAllaNov](https://x.com/ForAllaNov/status/2132488530177986695) · **Category**: `i2v-first-last-frame` · **Duration**: `25.0s` · **Aspect**: `16:9` · **Likes**: `0`

```text
Generated from a single image and a text prompt in Kling 4.5 Preview. The model follows the prompt precisely—no background music, just sound effects, exactly what I wanted. Super! Created with KlingAI @Kling_ai
```

## Complete Index of All 553 Cases by Category

### 45s Long-Form & Multi-Cut (98 cases)

| Code | Type | Lang | Dur | Aspect | Creator | Summary & Source |
| --- | --- | --- | --- | --- | --- | --- |
| K45-005 | `original` | `en` | 45s | 16:9 | @OrctonAI | [First test using Kling 4.5 preview (45s)](https://x.com/OrctonAI/status/2131341408787116173) |
| K45-006 | `original` | `en` | 45s | 16:9 | @Alin_Reaper05 | [And here is another Kling 4.5 preview video, hope you like it You ca](https://x.com/Alin_Reaper05/status/2131407100454768841) |
| K45-010 | `original` | `en` | 45s | 9:16 | @GlitterPixely | [Kling 4.5 Preview (45s)](https://x.com/GlitterPixely/status/2132308542375837805) |
| K45-013 | `original` | `tr` | 45s | 16:9 | @ozansihay | [Kling 4.5 45s Multi-Cut Storyboard by @ozansihay (45s)](https://x.com/ozansihay/status/2132192164897796275) |
| K45-023 | `original` | `en` | 45s | 16:9 | @Alin_Reaper05 | [Good morning, everyone, I hope you have a great day. I feel like thi](https://x.com/Alin_Reaper05/status/2132383621302440198) |
| K45-030 | `original` | `en` | 45s | 16:9 | @HBCoop_ | [One 45-second generation in Kling 4.5 Preview with no cuts](https://x.com/HBCoop_/status/2132219829042258103) |
| K45-035 | `original` | `en` | 45s | 16:9 | @CurieuxExplorer | [The future of robotics isn't just about what machines can do, but wh](https://x.com/CurieuxExplorer/status/2131387768886685996) |
| K45-045 | `original` | `en` | 27s | 16:9 | @Aygramm_ | [Update: i finally got my hands on Kling 4.5 through Higgsfield. This](https://x.com/Aygramm_/status/2132531508749746358) |
| K45-081 | `original` | `en` | 45s | 16:9 | @Diplomeme | [He stole the wrong pizza (45s)](https://x.com/Diplomeme/status/2132520055258902958) |
| K45-099 | `original` | `en` | 121s | 9:16 | @jetnetcomtr | [Kling 4.5 45s Multi-Cut Storyboard by @jetnetcomtr (121s)](https://x.com/jetnetcomtr/status/2132578713477038573) |
| K45-118 | `method` | `ja` | 45s | 16:9 | @studio_oneroom | [[JA] Kling 4.5 Preview](https://x.com/studio_oneroom/status/2132072499055837436) |
| K45-120 | `method` | `ja` | 45s | 16:9 | @DTcoporation | [[JA] Kling 4.5 preview1080p](https://x.com/DTcoporation/status/2131593806323806355) |
| K45-124 | `method` | `ja` | 45s | 16:9 | @DTcoporation | [[JA] Kling 4.5 preview1080p](https://x.com/DTcoporation/status/2132329605268931019) |
| K45-136 | `method` | `ja` | 26s | 16:9 | @tebasaki3D | [[JA] Kling 4.5 Preview](https://x.com/tebasaki3D/status/2131903953185182107) |
| K45-144 | `method` | `ja` | 45s | 21:9 | @h64g_ | [[JA] Kling 4.5 Preview #KlingAI @Kling_ai](https://x.com/h64g_/status/2131306957193793633) |
| K45-151 | `method` | `en` | 45s | 16:9 | @WuxiaRocks | [Early Access: Can we make a show in 45 seconds? Yes, we can. With Kl](https://x.com/WuxiaRocks/status/2131707835939684365) |
| K45-159 | `method` | `ja` | 45s | 16:9 | @333mic999 | [[JA] KlingAI @Kling_ai](https://x.com/333mic999/status/2132487048988901829) |
| K45-167 | `method` | `ja` | 45s | 16:9 | @neco1751662 | [[JA] Kling 4.5 Preview](https://x.com/neco1751662/status/2131687577413714171) |
| K45-171 | `method` | `ko` | 53s | 16:9 | @newtake_korea | [[KO] Kling 4.5 Preview, Newtake !](https://x.com/newtake_korea/status/2132490805470531739) |
| K45-175 | `method` | `ja` | 45s | 16:9 | @Ryuki_Yano | [[JA] Kling 4.5 Preview](https://x.com/Ryuki_Yano/status/2132470816394899773) |
| K45-185 | `method` | `en` | 45s | 16:9 | @AbemelechM | [Kling 4.5 Preview is officially out to public! (45s)](https://x.com/AbemelechM/status/2132507985364623592) |
| K45-195 | `method` | `en` | 40s | 9:16 | @AI_Timemachine | [Is this how future looks like? (40s)](https://x.com/AI_Timemachine/status/2132520545304633850) |
| K45-199 | `excerpt` | `en` | 45s | 16:9 | @Artsvisiongb | [I can't stop experimenting. Kling 4.5 is insane! (45s)](https://x.com/Artsvisiongb/status/2132185229800730888) |
| K45-210 | `excerpt` | `ja` | 45s | 16:9 | @beatjurny | [Kling 4.5 45s Multi-Cut Storyboard by @beatjurny](https://x.com/beatjurny/status/2131380818996277604) |
| K45-212 | `excerpt` | `en` | 45s | 4:3 | @Skyebrows | [Yeah I think my prompt needs work lol... but please enjoy this total](https://x.com/Skyebrows/status/2132566616550543791) |
| K45-217 | `excerpt` | `ja` | 45s | 16:9 | @Ryuki_Yano | [[JA] Kling 4.5 Preview451on1](https://x.com/Ryuki_Yano/status/2132267015515890149) |
| K45-224 | `excerpt` | `en` | 30s | 16:9 | @0xInk_ | [Nightdrive on Kling 4.5 (30s)](https://x.com/0xInk_/status/2132509583394656572) |
| K45-225 | `excerpt` | `ja` | 30s | 16:9 | @nbykos | [Kling 4.5 45s Multi-Cut Storyboard by @nbykos](https://x.com/nbykos/status/2131302528436572496) |
| K45-226 | `excerpt` | `ja` | 45s | 16:9 | @keshiAIart | [[JA] Kling 4.5 Preview](https://x.com/keshiAIart/status/2132484829795271035) |
| K45-227 | `excerpt` | `ja` | 45s | 9:16 | @seiiiiiiiiiiru | [[JA] Kling 4.5 Preview45](https://x.com/seiiiiiiiiiiru/status/2131273255348523365) |
| K45-229 | `excerpt` | `en` | 45s | 16:9 | @BodySwapX | [I can't actually believe what I'm seeing (45s)](https://x.com/BodySwapX/status/2132542727124394437) |
| K45-234 | `excerpt` | `ja` | 45s | 16:9 | @PPP_if | [Kling 4.5 45s Multi-Cut Storyboard by @PPP_if](https://x.com/PPP_if/status/2132029885501800611) |
| K45-237 | `excerpt` | `ar` | 42s | 16:9 | @3zdfy | [Kling 4.5 45s Multi-Cut Storyboard by @3zdfy (42s)](https://x.com/3zdfy/status/2132478010129342574) |
| K45-240 | `excerpt` | `en` | 45s | 16:9 | @azed_ai | [Kling 4.5 Preview (45s)](https://x.com/azed_ai/status/2131881714242965885) |
| K45-254 | `excerpt` | `ja` | 42s | 16:9 | @hibi_ai__ | [[JA] ‥Kling](https://x.com/hibi_ai__/status/2131746835027079569) |
| K45-256 | `excerpt` | `en` | 45s | 16:9 | @opener_ai | [Mind-blown by what Kling 4.5 can do! Huge thanks to @IamEmily2050 fo](https://x.com/opener_ai/status/2132319321284387221) |
| K45-259 | `excerpt` | `tl` | 45s | 16:9 | @musisemot | [Kling 4.5 45s Multi-Cut Storyboard by @musisemot (45s)](https://x.com/musisemot/status/2132504820057842157) |
| K45-274 | `excerpt` | `en` | 49s | 16:9 | @FotachuARGUY | [ONEPIECE THIS IS WHAT ANIMATION LOOKS LIKE IN 2026 (49s)](https://x.com/FotachuARGUY/status/2132500876560351567) |
| K45-281 | `excerpt` | `ja` | 29s | 9:16 | @aoki_tosh | [[JA] Kling 4.5 Preview](https://x.com/aoki_tosh/status/2132501702020595965) |
| K45-282 | `excerpt` | `en` | 25s | 1:1 | @mariagpts_ | [i only made ONE page. Higgsfield Kling 4.5 did everything else](https://x.com/mariagpts_/status/2132585260840095996) |
| K45-285 | `excerpt` | `ja` | 30s | 16:9 | @genel_ai | [[JA] by Kling 4.5 Preview](https://x.com/genel_ai/status/2131551194141311085) |
| K45-288 | `excerpt` | `en` | 45s | 16:9 | @kraqvoid | [A phone diary of an ordinary day (45s)](https://x.com/kraqvoid/status/2132370002468544934) |
| K45-291 | `excerpt` | `ja` | 45s | 16:9 | @hiromi_sound | [[JA] Kling 4.5 Preview](https://x.com/hiromi_sound/status/2132254758824206417) |
| K45-294 | `excerpt` | `ja` | 45s | 16:9 | @h64g_ | [[JA] Kling 4.5 Preview](https://x.com/h64g_/status/2131358211118960813) |
| K45-296 | `excerpt` | `ja` | 32s | 16:9 | @tebasaki3D | [[JA] Kling 4.5 Preview](https://x.com/tebasaki3D/status/2132459296697069778) |
| K45-302 | `excerpt` | `ja` | 45s | 16:9 | @333mic999 | [[JA] KlingAI @Kling_ai](https://x.com/333mic999/status/2131773687234003100) |
| K45-306 | `excerpt` | `en` | 45s | 16:9 | @bykareemking | [Literally my first test of Kling 4.5 Preview. I used only prompt and](https://x.com/bykareemking/status/2131477873613492658) |
| K45-308 | `excerpt` | `ja` | 45s | 16:9 | @seisei_ai_1st | [[JA] Kling45 Preview](https://x.com/seisei_ai_1st/status/2131975133191647614) |
| K45-311 | `excerpt` | `en` | 45s | 16:9 | @hytmIA | [I asked Higgsfield Kling 4.5 for one football match (45s)](https://x.com/hytmIA/status/2132582839451287676) |
| K45-312 | `excerpt` | `zh` | 45s | 3:4 | @sleepy0x13 | [Kling 4.5 45s Multi-Cut Storyboard by @sleepy0x13 (45s)](https://x.com/sleepy0x13/status/2131589746812129759) |
| K45-313 | `excerpt` | `ja` | 44s | 16:9 | @wakawakkachan | [[JA] Kling 4.5 Preview…](https://x.com/wakawakkachan/status/2132444075131609189) |
| K45-315 | `excerpt` | `en` | 45s | 16:9 | @Artedeingenio | [My first tests with Kling 4.5 Preview have been genuinely impressive](https://x.com/Artedeingenio/status/2132504288853164543) |
| K45-326 | `excerpt` | `ja` | 45s | 16:9 | @Ryuki_Yano | [[JA] Kling 4.5 Preview451on1](https://x.com/Ryuki_Yano/status/2132381534166606157) |
| K45-328 | `excerpt` | `ja` | 45s | 16:9 | @Ryuki_Yano | [[JA] Kling 4.5 Preview45](https://x.com/Ryuki_Yano/status/2132315310154035694) |
| K45-332 | `excerpt` | `en` | 9s | 16:9 | @supervzyn | [Messing around with Kling 4.5 connected to Claude today (9s)](https://x.com/supervzyn/status/2132560261492183217) |
| K45-334 | `excerpt` | `ja` | 32s | 16:9 | @sankakuten91256 | [[JA] Kling 4.5 Preview](https://x.com/sankakuten91256/status/2132317609941156284) |
| K45-336 | `excerpt` | `en` | 15s | 9:16 | @JamilAI55 | [AI video generation is getting better at understanding what creators](https://x.com/JamilAI55/status/2132507393070358616) |
| K45-338 | `excerpt` | `en` | 45s | 16:9 | @katamaris4ever | [The AI video model race is getting crazy, y'all! Was able to test ou](https://x.com/katamaris4ever/status/2131454735546818825) |
| K45-339 | `excerpt` | `zh` | 42s | 16:9 | @ThanksuTrump | [Kling 4.5 45s Multi-Cut Storyboard by @ThanksuTrump (42s)](https://x.com/ThanksuTrump/status/2132444439029379338) |
| K45-346 | `excerpt` | `en` | 45s | 16:9 | @Chengzilhy | [A new era of animation is here (45s)](https://x.com/Chengzilhy/status/2132516083601203637) |
| K45-348 | `excerpt` | `ja` | 45s | 9:16 | @alupbn121 | [[JA] @Kling_ai Kling 4.5 Preview](https://x.com/alupbn121/status/2132462754133086621) |
| K45-349 | `excerpt` | `ja` | 30s | 16:9 | @_3912657840 | [[JA] Kling 4.5 Preview](https://x.com/_3912657840/status/2132494095604166842) |
| K45-350 | `excerpt` | `zh` | 42s | 16:9 | @jkjkjk3821889 | [Kling 4.5 45s Multi-Cut Storyboard by @jkjkjk3821889 (42s)](https://x.com/jkjkjk3821889/status/2132443981703446613) |
| K45-357 | `excerpt` | `en` | 30s | 9:16 | @DiabloNemesis | [kling 4.5 preview (30s)](https://x.com/DiabloNemesis/status/2132496189170016674) |
| K45-360 | `excerpt` | `ja` | 45s | 16:9 | @seiiiiiiiiiiru | [[JA] Kling 4.5 Preview](https://x.com/seiiiiiiiiiiru/status/2131566660805079076) |
| K45-369 | `excerpt` | `en` | 45s | 16:9 | @FonBorri | [Kling 4.5 Preview test: the king of all beasts gathers the mythical](https://x.com/FonBorri/status/2132277501770772629) |
| K45-383 | `excerpt` | `en` | 123s | 16:9 | @Yashkm77 | [With one prompt using the new Kling 4.5 model, I was able to generat](https://x.com/Yashkm77/status/2132566625631285499) |
| K45-395 | `excerpt` | `ja` | 40s | 9:16 | @DiDiDi0045 | [[JA] Kling 4.5 Preview](https://x.com/DiDiDi0045/status/2132465593857306701) |
| K45-405 | `excerpt` | `en` | 45s | 16:9 | @94vanAI | [no need prompt—— kling 4.5 (45s)](https://x.com/94vanAI/status/2132524291568857146) |
| K45-411 | `excerpt` | `en` | 42s | 16:9 | @Tech_Apex0 | [A New Era of AI Animation Has Arrived! (42s)](https://x.com/Tech_Apex0/status/2132512517578698772) |
| K45-418 | `excerpt` | `en` | 45s | 21:9 | @_wib_ | [Ok... @Kling_ai I'm very impressed ! (45s)](https://x.com/_wib_/status/2131874924629487798) |
| K45-419 | `excerpt` | `zh` | 45s | 16:9 | @kfthankyou | [Kling 4.5 45s Multi-Cut Storyboard by @kfthankyou (45s)](https://x.com/kfthankyou/status/2131941729842704442) |
| K45-422 | `excerpt` | `en` | 73s | 16:9 | @ahmd_jabr15225 | [⁦#ONEPIECE1199⁩ هذا ما يمكن أن ينتجه برنامج KLING 4.5 PREVIEW على HI](https://x.com/ahmd_jabr15225/status/2132579103895330842) |
| K45-430 | `excerpt` | `en` | 26s | 16:9 | @AprilAIChannel | [A Lucy-inspired image + a prompt Kling is truly incredible!](https://x.com/AprilAIChannel/status/2132422252754845941) |
| K45-435 | `excerpt` | `ko` | 45s | 1:1 | @mideum1004 | [[KO] Kling 4.5 Preview Coming Soon to Renoise](https://x.com/mideum1004/status/2132511753842110482) |
| K45-436 | `excerpt` | `tr` | 45s | 16:9 | @0kncn | [Kling 4.5 45s Multi-Cut Storyboard by @0kncn (45s)](https://x.com/0kncn/status/2132582009935413427) |
| K45-438 | `excerpt` | `en` | 45s | 16:9 | @irierubz | [Forgive me, for I am about to sin (45s)](https://x.com/irierubz/status/2132583921368084711) |
| K45-444 | `excerpt` | `ja` | 9s | 16:9 | @poruru_ai | [Kling 4.5 45s Multi-Cut Storyboard by @poruru_ai](https://x.com/poruru_ai/status/2132522547430424952) |
| K45-455 | `excerpt` | `en` | 45s | 16:9 | @itamkio | [THE LAST CLOCKMAKER · 45 seconds, one prompt, one generation. Kling](https://x.com/itamkio/status/2131953461080027432) |
| K45-462 | `excerpt` | `ja` | 45s | 16:9 | @ukopami | [Kling 4.5 45s Multi-Cut Storyboard by @ukopami](https://x.com/ukopami/status/2132566279815135330) |
| K45-475 | `excerpt` | `zh` | 30s | 3:4 | @mmlong8 | [Kling 4.5 45s Multi-Cut Storyboard by @mmlong8 (30s)](https://x.com/mmlong8/status/2132451551482720344) |
| K45-486 | `excerpt` | `en` | 45s | 1:1 | @yvstudio_ | [Testing Kling 4.5 preview on @higgsfield (45s)](https://x.com/yvstudio_/status/2132578138295255433) |
| K45-487 | `excerpt` | `en` | 185s | 16:9 | @LightmodeIsha | [With one prompt using the new Kling 4.5 model, I was able to generat](https://x.com/LightmodeIsha/status/2132521276896170115) |
| K45-488 | `excerpt` | `en` | 45s | 16:9 | @vonelus | [Boxing with Kling 4.5 (45s)](https://x.com/vonelus/status/2132582894397001748) |
| K45-490 | `excerpt` | `ja` | 45s | 16:9 | @kinopioai_ai | [[JA] Kling4.5 preview](https://x.com/kinopioai_ai/status/2132514905777725464) |
| K45-492 | `excerpt` | `zh` | 29s | 3:4 | @mmlong8 | [Kling 4.5 45s Multi-Cut Storyboard by @mmlong8 (29s)](https://x.com/mmlong8/status/2131293205631246635) |
| K45-497 | `excerpt` | `en` | 25s | 16:9 | @HBCoop_ | [A mountain rescue in 25 seconds: the winchman is lowered to the ledg](https://x.com/HBCoop_/status/2132491898447392912) |
| K45-500 | `excerpt` | `ja` | 45s | 16:9 | @tetumemo | [[JA] Kling 4.545](https://x.com/tetumemo/status/2132426643704824178) |
| K45-501 | `excerpt` | `ja` | 41s | 16:9 | @bosusensei2 | [[JA] Kling 4.5 preview…](https://x.com/bosusensei2/status/2132490947065946265) |
| K45-504 | `excerpt` | `ja` | 46s | 16:9 | @FalconG_J | [Kling 4.5 45s Multi-Cut Storyboard by @FalconG_J](https://x.com/FalconG_J/status/2132092240499765450) |
| K45-512 | `excerpt` | `zh` | 42s | 16:9 | @bbu66396115 | [Kling 4.5 45s Multi-Cut Storyboard by @bbu66396115 (42s)](https://x.com/bbu66396115/status/2132470001529737472) |
| K45-533 | `excerpt` | `tl` | 30s | 16:9 | @celsi_art | [Kling 4.5 45s Multi-Cut Storyboard by @celsi_art (30s)](https://x.com/celsi_art/status/2132511867054809194) |
| K45-535 | `excerpt` | `ja` | 35s | 16:9 | @double_burger_2 | [[JA] —— Kling 4.5](https://x.com/double_burger_2/status/2132573591992418575) |
| K45-537 | `excerpt` | `ko` | 45s | 16:9 | @NiramanaAI | [Kling 4.5 45s Multi-Cut Storyboard by @NiramanaAI](https://x.com/NiramanaAI/status/2131628012898746647) |
| K45-541 | `excerpt` | `en` | 45s | 16:9 | @AbemelechM | [Attempt #2 with Kling 4.5 Preview (45s)](https://x.com/AbemelechM/status/2132509385805205972) |
| K45-550 | `excerpt` | `fr` | 43s | 16:9 | @Millionla | [Kling 4.5 45s Multi-Cut Storyboard by @Millionla (43s)](https://x.com/Millionla/status/2132522091576496367) |
| K45-551 | `excerpt` | `en` | 45s | 16:9 | @sehosohn | [ok kling 4.5 is actually insane (45s)](https://x.com/sehosohn/status/2132521686021108160) |
| K45-553 | `excerpt` | `en` | 45s | 16:9 | @FableForge_AI | [She just wanted to confess her feelings, but couldn't get a single w](https://x.com/FableForge_AI/status/2132585188517629975) |

### Cinema, Action & VFX (79 cases)

| Code | Type | Lang | Dur | Aspect | Creator | Summary & Source |
| --- | --- | --- | --- | --- | --- | --- |
| K45-022 | `original` | `en` | 45s | 16:9 | @AI__TSUBAKI | [Kling 4.5 Preview (45s)](https://x.com/AI__TSUBAKI/status/2131365359529918498) |
| K45-029 | `original` | `ja` | 45s | 16:9 | @studio_oneroom | [[JA] Kling 4.5 Preview](https://x.com/studio_oneroom/status/2132441537543815294) |
| K45-038 | `original` | `ja` | 45s | 16:9 | @renataro9 | [[JA] THE FLOWER THIEF](https://x.com/renataro9/status/2131587410303844825) |
| K45-043 | `original` | `en` | 45s | 16:9 | @steftranquillin | [Here's my latest short video made using the latest flagship model fr](https://x.com/steftranquillin/status/2131821036559605770) |
| K45-044 | `original` | `en` | 167s | 16:9 | @davincisdigital | [Kling 4.5 @Kling_ai first look - and it is incredible! (167s)](https://x.com/davincisdigital/status/2131379976221995440) |
| K45-055 | `original` | `en` | 45s | 16:9 | @imvn_noir | [made with Kling 4.5 preview. The official Kling 4.5 flagship model i](https://x.com/imvn_noir/status/2131388101562114108) |
| K45-058 | `original` | `ja` | 60s | 16:9 | @xc5_ | [[JA] AICapCut](https://x.com/xc5_/status/2132512273164099735) |
| K45-067 | `original` | `en` | 15s | 16:9 | @sheyladess | [this flamenco dancer doesn't exist and neither does the rain](https://x.com/sheyladess/status/2132560584428118263) |
| K45-076 | `original` | `ja` | 45s | 4:3 | @not_fukuda | [[JA] Kling 4.5 Preview](https://x.com/not_fukuda/status/2131797712106639781) |
| K45-079 | `original` | `en` | 45s | 9:16 | @technoundrworld | [**SOUL.exe** (45s)](https://x.com/technoundrworld/status/2131281192033157625) |
| K45-093 | `original` | `zh` | 45s | 16:9 | @Minsi_AI | [Kling 4.5 Cinema & Action VFX by @Minsi_AI (45s)](https://x.com/Minsi_AI/status/2131646691585777951) |
| K45-096 | `original` | `en` | 23s | 9:16 | @NiramanaAI | [Kling 4.5 Preview is in early testing: –45s clips, per testers](https://x.com/NiramanaAI/status/2131621871867322691) |
| K45-115 | `original` | `en` | 8s | 4:3 | @BeyondCtx | [Test the shot at 480p first, then render the keeper in 1080p](https://x.com/BeyondCtx/status/2132518513680212065) |
| K45-125 | `method` | `en` | 45s | 16:9 | @FellMentKE | [Who knew AI-generated action scenes could get THIS intense?!](https://x.com/FellMentKE/status/2132497216862663077) |
| K45-127 | `method` | `ja` | 45s | 16:9 | @DTcoporation | [[JA] Kling 4.5 preview480p](https://x.com/DTcoporation/status/2131418024666361956) |
| K45-129 | `method` | `en` | 15s | 16:9 | @AIwithkhan | [Kling 4.5 Preview will soon join the video model lineup on @dzine_ai](https://x.com/AIwithkhan/status/2132506241352274275) |
| K45-130 | `method` | `ja` | 45s | 16:9 | @agi_aibusi | [[JA] Kling 4.5 Preview](https://x.com/agi_aibusi/status/2131699087586328885) |
| K45-138 | `method` | `ja` | 15s | 16:9 | @neco1751662 | [[JA] Kling 4.5 preview draft 480p](https://x.com/neco1751662/status/2131405987907338435) |
| K45-141 | `method` | `ja` | 20s | 1:1 | @Toshi_nyaruo_AI | [[JA] [PR] Kling 4.5 Preview](https://x.com/Toshi_nyaruo_AI/status/2131691758748869019) |
| K45-143 | `method` | `zh` | 45s | 16:9 | @xiaohu | [Kling 4.5 Cinema & Action VFX by @xiaohu (45s)](https://x.com/xiaohu/status/2132494786926133459) |
| K45-145 | `method` | `en` | 15s | 16:9 | @iamrealsnow | [One feature that shouldn't be overlooked in Kling 4.5 Preview is its](https://x.com/iamrealsnow/status/2132510276453109916) |
| K45-150 | `method` | `en` | 11s | 16:9 | @FlyoverBase | [Kling does not give up. I tried to get this shot correct on a differ](https://x.com/FlyoverBase/status/2131532760351404052) |
| K45-152 | `method` | `en` | 15s | 1:1 | @opener_ai | [Wow, Kling 4.5 Preview is way beyond what I expected (15s)](https://x.com/opener_ai/status/2131541783331164350) |
| K45-156 | `method` | `ja` | 45s | 16:9 | @wtry1102 | [[JA] Kling 4.5 Preview 452](https://x.com/wtry1102/status/2131726070881935548) |
| K45-186 | `method` | `ko` | 22s | 9:16 | @NiramanaAI | [[KO] Kling 4.5 Preview . 3~45](https://x.com/NiramanaAI/status/2131627881545822232) |
| K45-187 | `method` | `en` | 15s | 16:9 | @88C888 | [The camera control in Kling 4.5 Preview is what caught my attention](https://x.com/88C888/status/2132511262886289671) |
| K45-200 | `excerpt` | `en` | 45s | 16:9 | @felixsanzm | [Kling 4.5 Preview by @Kling_ai is coming to Runware soon! what I lik](https://x.com/felixsanzm/status/2131463355365732422) |
| K45-203 | `excerpt` | `ja` | 14s | 9:16 | @nbykos | [[JA] Kling 4.5 Preview](https://x.com/nbykos/status/2131304368188330094) |
| K45-204 | `excerpt` | `zh` | 77s | 16:9 | @niulaibaola | [Kling 4.5 Cinema & Action VFX by @niulaibaola (77s)](https://x.com/niulaibaola/status/2132334738216296730) |
| K45-208 | `excerpt` | `ja` | 20s | 16:9 | @nbykos | [Kling 4.5 Cinema & Action VFX by @nbykos](https://x.com/nbykos/status/2131296003777294407) |
| K45-213 | `excerpt` | `ja` | 42s | 16:9 | @SSSS_CRYPTOMAN | [[JA] Kling 4.5 Preview](https://x.com/SSSS_CRYPTOMAN/status/2132279412309848560) |
| K45-216 | `excerpt` | `ja` | 45s | 16:9 | @towya_aillust | [Kling 4.5 Cinema & Action VFX by @towya_aillust](https://x.com/towya_aillust/status/2131720079981310390) |
| K45-218 | `excerpt` | `en` | 180s | 16:9 | @Kling_ai | [Who needs speed ramps when the action hits this hard? (180s)](https://x.com/Kling_ai/status/2132489260481613928) |
| K45-222 | `excerpt` | `ja` | 45s | 16:9 | @ryo05m | [[JA] Kling 4.5 Preview](https://x.com/ryo05m/status/2132042476542456159) |
| K45-228 | `excerpt` | `ja` | 10s | 3:4 | @nbykos | [[JA] Kling 4.5 Preview](https://x.com/nbykos/status/2131301244316868647) |
| K45-233 | `excerpt` | `zh` | 45s | 16:9 | @niulaibaola | [Kling 4.5 Cinema & Action VFX by @niulaibaola (45s)](https://x.com/niulaibaola/status/2132298635987808754) |
| K45-239 | `excerpt` | `en` | 45s | 16:9 | @dee_naliaks | [Kling 4.5 Preview, you didn't have to go THIS hard (45s)](https://x.com/dee_naliaks/status/2132498622650671365) |
| K45-244 | `excerpt` | `en` | 45s | 16:9 | @WuxiaRocks | [Early Access: My first test with the new Kling 4.5 Preview. I think](https://x.com/WuxiaRocks/status/2131554038642847857) |
| K45-248 | `excerpt` | `ja` | 30s | 16:9 | @dave392750 | [[JA] Kling 4.5 Preview](https://x.com/dave392750/status/2131688903170273295) |
| K45-257 | `excerpt` | `en` | 14s | 9:16 | @AIwithSynthia | [AI filmmaking gets a lot more interesting when you can control both](https://x.com/AIwithSynthia/status/2132512547358335419) |
| K45-260 | `excerpt` | `en` | 45s | 16:9 | @WuxiaRocks | [Early Access: More Wuxia fight test with Kling 4.5 Preview. This mod](https://x.com/WuxiaRocks/status/2131636748774166987) |
| K45-262 | `excerpt` | `zh` | 45s | 21:9 | @xiaohu | [Kling 4.5 Cinema & Action VFX by @xiaohu (45s)](https://x.com/xiaohu/status/2131362694494388585) |
| K45-269 | `excerpt` | `en` | 45s | 16:9 | @felixsanzm | [Kling 4.5 Preview is coming to @runware soon! up to 45s in one gener](https://x.com/felixsanzm/status/2131771843698630947) |
| K45-272 | `excerpt` | `ja` | 23s | 16:9 | @onofumi_AI | [[JA] Kling(@Kling_ai )4.5 Preview](https://x.com/onofumi_AI/status/2131265906336796853) |
| K45-278 | `excerpt` | `ja` | 46s | 16:9 | @Nokosu_kansoku | [[JA] Kling 4.5 Preview Kling 4.5 Preview](https://x.com/Nokosu_kansoku/status/2131901925570556329) |
| K45-280 | `excerpt` | `en` | 15s | 16:9 | @SimplyAnnisa | [45 seconds in a single generation is already interesting (15s)](https://x.com/SimplyAnnisa/status/2132505181917249790) |
| K45-297 | `excerpt` | `en` | 15s | 16:9 | @mariwyul | [a robot just made the cleanest latte art i've seen all year](https://x.com/mariwyul/status/2132560036224205291) |
| K45-301 | `excerpt` | `en` | 15s | 16:9 | @Thiagorguez | [wait, this is one prompt?? (15s)](https://x.com/Thiagorguez/status/2132560431034360000) |
| K45-320 | `excerpt` | `en` | 10s | 1:1 | @zodchiii | [how many tries do you think this took? (10s)](https://x.com/zodchiii/status/2132518452141416514) |
| K45-323 | `excerpt` | `en` | 20s | 21:9 | @os_orabi | [Awakening of the Frost Titan (20s)](https://x.com/os_orabi/status/2132513449150173410) |
| K45-333 | `excerpt` | `en` | 15s | 16:9 | @RizwanAly07 | [Kling 4.5 Preview has some interesting improvements for scenes with](https://x.com/RizwanAly07/status/2132511464317747506) |
| K45-340 | `excerpt` | `zh` | 45s | 16:9 | @nanyuan0412 | [Kling 4.5 Cinema & Action VFX by @nanyuan0412 (45s)](https://x.com/nanyuan0412/status/2132500804649271638) |
| K45-343 | `excerpt` | `ja` | 15s | 16:9 | @challenger_ND | [[JA] Kling 4.5 Preview](https://x.com/challenger_ND/status/2132257804249620661) |
| K45-344 | `excerpt` | `en` | 45s | 1:1 | @TechieBySA | [Never interrupt a chef mid-wok (45s)](https://x.com/TechieBySA/status/2132584999790735855) |
| K45-352 | `excerpt` | `ja` | 10s | 3:4 | @nagin2ko | [[JA] Kling 4.5 Preview](https://x.com/nagin2ko/status/2132575045960814941) |
| K45-373 | `excerpt` | `ja` | 45s | 16:9 | @SSSS_CRYPTOMAN | [[JA] Kling 4.5 Preview GTA](https://x.com/SSSS_CRYPTOMAN/status/2132396136497553791) |
| K45-388 | `excerpt` | `en` | 20s | 16:9 | @Dayzer__ | [Kling 4.5 Cinema & Action VFX by @Dayzer__ (20s)](https://x.com/Dayzer__/status/2132558371215814823) |
| K45-400 | `excerpt` | `en` | 15s | 16:9 | @AlexM12jx | [The way Kling 4.5 Preview handles movement is worth paying attention](https://x.com/AlexM12jx/status/2132510121930740112) |
| K45-404 | `excerpt` | `en` | 15s | 16:9 | @mirali6is | [Toshi’s @ToshiArte Daily Challenge: Ramen (15s)](https://x.com/mirali6is/status/2132515804881314234) |
| K45-414 | `excerpt` | `ja` | 69s | 16:9 | @yarakashiyama_ | [[JA] Kling 4.5 Preview](https://x.com/yarakashiyama_/status/2132585168032407958) |
| K45-416 | `excerpt` | `ja` | 45s | 4:3 | @getkomusen | [[JA] Kling 4.5 Preview](https://x.com/getkomusen/status/2132581395377635630) |
| K45-417 | `excerpt` | `zh` | 30s | 16:9 | @lanshu | [Kling 4.5 Cinema & Action VFX by @lanshu (30s)](https://x.com/lanshu/status/2132255865206092234) |
| K45-425 | `excerpt` | `ja` | 25s | 16:9 | @nbykos | [[JA] Kling 4.5 Preview](https://x.com/nbykos/status/2132585191768232394) |
| K45-434 | `excerpt` | `en` | 15s | 16:9 | @jji1jj | [One simple idea, an entire sequence of shots (15s)](https://x.com/jji1jj/status/2132510392689869093) |
| K45-450 | `excerpt` | `zh` | 15s | 9:16 | @mmlong8 | [Kling 4.5 Cinema & Action VFX by @mmlong8 (15s)](https://x.com/mmlong8/status/2131406760749785491) |
| K45-463 | `excerpt` | `en` | 45s | 16:9 | @b1rkh0ff | [Kling 4.5 is sick! (45s)](https://x.com/b1rkh0ff/status/2132582510374650235) |
| K45-469 | `excerpt` | `en` | 44s | 16:9 | @ivnways | [Here's another thing I find interesting about Kling 4.5 Preview: how](https://x.com/ivnways/status/2132515172606460233) |
| K45-472 | `excerpt` | `ja` | 15s | 16:9 | @applete77191758 | [[JA] higgsfieldKling4.5!](https://x.com/applete77191758/status/2132497402846400946) |
| K45-473 | `excerpt` | `ja` | 45s | 16:9 | @Mayone_Iz12 | [[JA] Kling 4.5 Preview](https://x.com/Mayone_Iz12/status/2132506373015691274) |
| K45-478 | `excerpt` | `en` | 15s | 16:9 | @girlxid | [Kling 4.5 Preview is coming to @dzine_ai (15s)](https://x.com/girlxid/status/2132506463390035983) |
| K45-493 | `excerpt` | `zh` | 20s | 4:3 | @mmlong8 | [Kling 4.5 Cinema & Action VFX by @mmlong8 (20s)](https://x.com/mmlong8/status/2131296798467879206) |
| K45-495 | `excerpt` | `ko` | 15s | 1:1 | @grrrr619 | [Kling 4.5 Cinema & Action VFX by @grrrr619](https://x.com/grrrr619/status/2132330041929580633) |
| K45-505 | `excerpt` | `en` | 15s | 16:9 | @Bisma7465 | [Kling 4.5 Preview is joining the @dzine_ai lineup soon (15s)](https://x.com/Bisma7465/status/2132513071583080892) |
| K45-517 | `excerpt` | `en` | 15s | 16:9 | @ai_anothony | [Fast action scenes are a pretty good test of any AI video model](https://x.com/ai_anothony/status/2132512107057078553) |
| K45-520 | `excerpt` | `en` | 15s | 16:9 | @ryanCarerhq1 | [45 seconds changes the way you think about writing video prompts](https://x.com/ryanCarerhq1/status/2132513417147580422) |
| K45-527 | `excerpt` | `en` | 18s | 16:9 | @Claireb_Ai | [Generating action is one thing, making that action easy to follow is](https://x.com/Claireb_Ai/status/2132515316177731918) |
| K45-531 | `excerpt` | `en` | 3s | 16:9 | @NigelWatsonTFTC | [So Kling 4.5 Preview managed to get me simple motions not even SD2.5](https://x.com/NigelWatsonTFTC/status/2132511405748478240) |
| K45-542 | `excerpt` | `zh` | 45s | 16:9 | @jiajunfree | [Kling 4.5 Cinema & Action VFX by @jiajunfree (45s)](https://x.com/jiajunfree/status/2132350277462470914) |
| K45-546 | `excerpt` | `en` | 15s | 16:9 | @Mr_Aiden_Ai | [Wait, Kling 4.5 Preview can handle all that movement without losing](https://x.com/Mr_Aiden_Ai/status/2132519804686966877) |

### Anime, 2D & Stylized 3D (37 cases)

| Code | Type | Lang | Dur | Aspect | Creator | Summary & Source |
| --- | --- | --- | --- | --- | --- | --- |
| K45-066 | `original` | `en` | 30s | 16:9 | @lakaipro | [Kling 4.5 Preview is LIVE on LAKAI (30s)](https://x.com/lakaipro/status/2132555460364714011) |
| K45-074 | `original` | `zh` | 30s | 16:9 | @Jackmudr | [Kling 4.5 Anime & Stylized Animation by @Jackmudr (30s)](https://x.com/Jackmudr/status/2132424610163327108) |
| K45-091 | `original` | `en` | 50s | 16:9 | @OfirBrown | [5 minutes until midnight. One impossible deadline. One cursed spell](https://x.com/OfirBrown/status/2132315499115446457) |
| K45-105 | `original` | `ja` | 28s | 16:9 | @SLT_OFFICIAL_JP | [[JA] Kling 4.5 PreviewAI](https://x.com/SLT_OFFICIAL_JP/status/2132124854447198619) |
| K45-168 | `method` | `ja` | 20s | 16:9 | @sankakuten91256 | [[JA] Kling 4.5 PreviewFirst frame](https://x.com/sankakuten91256/status/2132472564828238243) |
| K45-201 | `excerpt` | `en` | 42s | 16:9 | @YaseenK7212 | [Holy shit THIS AI Anime is giving me goosebumps (42s)](https://x.com/YaseenK7212/status/2132440228300214604) |
| K45-209 | `excerpt` | `ja` | 11s | 16:9 | @28inkya | [[JA] AIKling 4.5 Preview](https://x.com/28inkya/status/2131775924614152685) |
| K45-221 | `excerpt` | `en` | 42s | 16:9 | @SarcasticIsabel | [This AI Anime Attack on Titan is mind blowing (42s)](https://x.com/SarcasticIsabel/status/2132575699001389339) |
| K45-231 | `excerpt` | `en` | 62s | 16:9 | @saizarkzs | [This AI anime fight is absolutely insane (62s)](https://x.com/saizarkzs/status/2132514488046018661) |
| K45-263 | `excerpt` | `ja` | 45s | 16:9 | @towya_aillust | [[JA] Kling 4.5 Preview](https://x.com/towya_aillust/status/2131787007588438502) |
| K45-264 | `excerpt` | `zh` | 311s | 21:9 | @xiaohu | [Kling 4.5 Anime & Stylized Animation by @xiaohu (311s)](https://x.com/xiaohu/status/2131410134723383471) |
| K45-266 | `excerpt` | `ja` | 120s | 16:9 | @dave392750 | [Kling 4.5 Anime & Stylized Animation by @dave392750](https://x.com/dave392750/status/2131956540777341136) |
| K45-276 | `excerpt` | `ja` | 19s | 1:1 | @nbykos | [Kling 4.5 Anime & Stylized Animation by @nbykos](https://x.com/nbykos/status/2132384024283005093) |
| K45-289 | `excerpt` | `ja` | 40s | 16:9 | @SSSS_CRYPTOMAN | [[JA] Kling 4.5](https://x.com/SSSS_CRYPTOMAN/status/2132267559143842075) |
| K45-298 | `excerpt` | `ja` | 45s | 16:9 | @SSSS_CRYPTOMAN | [[JA] Kling 4.5](https://x.com/SSSS_CRYPTOMAN/status/2132025915878388020) |
| K45-300 | `excerpt` | `ja` | 14s | 3:4 | @masukarasulove | [Kling 4.5 Anime & Stylized Animation by @masukarasulove](https://x.com/masukarasulove/status/2132435704206798862) |
| K45-304 | `excerpt` | `ja` | 85s | 16:9 | @TechTalkNAVI | [[JA] ― ASHFANG](https://x.com/TechTalkNAVI/status/2132042278189642216) |
| K45-337 | `excerpt` | `zh` | 32s | 16:9 | @happy20250912 | [Kling 4.5 Anime & Stylized Animation by @happy20250912 (32s)](https://x.com/happy20250912/status/2132487510727229754) |
| K45-347 | `excerpt` | `en` | 10s | 1:1 | @dyfwsammy | [BRO. I DID NOT EXPECT THAT EYE AT THE END (10s)](https://x.com/dyfwsammy/status/2132520949283184941) |
| K45-385 | `excerpt` | `zh` | 45s | 1:1 | @derek_wall90176 | [Kling 4.5 Anime & Stylized Animation by @derek_wall90176 (45s)](https://x.com/derek_wall90176/status/2131312225348723151) |
| K45-392 | `excerpt` | `en` | 45s | 16:9 | @TechyTricksAI | [Kling 4.5 is seriously impressive (45s)](https://x.com/TechyTricksAI/status/2132532390484463806) |
| K45-401 | `excerpt` | `en` | 45s | 16:9 | @dinggenius2202 | [Kling 4.5 Anime & Stylized Animation by @dinggenius2202 (45s)](https://x.com/dinggenius2202/status/2132512438847185272) |
| K45-402 | `excerpt` | `ja` | 50s | 16:9 | @TechTalkNAVI | [[JA] ※KLING4.5 Preview](https://x.com/TechTalkNAVI/status/2132508645753803132) |
| K45-412 | `excerpt` | `en` | 15s | 3:4 | @ForAllaNov | [Kling 4.5 Preview (15s)](https://x.com/ForAllaNov/status/2131846679360119004) |
| K45-423 | `excerpt` | `en` | 45s | 16:9 | @HeTeng66261 | [Early creator clip from Kling 4.5 Preview: 45 seconds straight of 2D](https://x.com/HeTeng66261/status/2132369502231023704) |
| K45-437 | `excerpt` | `zh` | 183s | 16:9 | @ADKinsoMaD | [Kling 4.5 Anime & Stylized Animation by @ADKinsoMaD (183s)](https://x.com/ADKinsoMaD/status/2132537491395907815) |
| K45-443 | `excerpt` | `en` | 9s | 3:4 | @cyberbose_ai | [Kling 4.5 Preview is wild. One prompt, pure 2D sketch energy breakin](https://x.com/cyberbose_ai/status/2132516332189196565) |
| K45-456 | `excerpt` | `en` | 32s | 16:9 | @kwirk_ai | [Kling 4.5 Preview is now live on Kwirk (32s)](https://x.com/kwirk_ai/status/2132513363611836520) |
| K45-468 | `excerpt` | `ja` | 45s | 16:9 | @MoveHiro1219 | [[JA] Higgsfield Kling 4.5 Preview](https://x.com/MoveHiro1219/status/2132529329087353149) |
| K45-489 | `excerpt` | `en` | 45s | 16:9 | @R8CH8Yang | [Kling 4.5 preview is so good at anime and dynamic movement](https://x.com/R8CH8Yang/status/2132582720056565774) |
| K45-502 | `excerpt` | `zh` | 30s | 3:4 | @AyccAI | [Kling 4.5 Anime & Stylized Animation by @AyccAI (30s)](https://x.com/AyccAI/status/2132296019044134937) |
| K45-508 | `excerpt` | `zh` | 15s | 16:9 | @0xCaib | [Kling 4.5 Anime & Stylized Animation by @0xCaib (15s)](https://x.com/0xCaib/status/2132521899423080537) |
| K45-514 | `excerpt` | `ja` | 30s | 4:3 | @nanohana_hanana | [[JA] Kling 4.5 Preview](https://x.com/nanohana_hanana/status/2132495435734646943) |
| K45-515 | `excerpt` | `zh` | 45s | 21:9 | @esrhengwu | [Kling 4.5 Anime & Stylized Animation by @esrhengwu (45s)](https://x.com/esrhengwu/status/2132518061173510460) |
| K45-523 | `excerpt` | `en` | 10s | 16:9 | @StableArtAI | [So with prompt, is it really needed to have: Kling 4.5 Preview Deliv](https://x.com/StableArtAI/status/2132500795106922844) |
| K45-526 | `excerpt` | `zh` | 45s | 16:9 | @0x5668 | [Kling 4.5 Anime & Stylized Animation by @0x5668 (45s)](https://x.com/0x5668/status/2132459550012063998) |
| K45-548 | `excerpt` | `en` | 24s | 21:9 | @dinggenius2202 | [Love this Anime (24s)](https://x.com/dinggenius2202/status/2132580134800736640) |

### Dialogue, Audio & Short Drama (57 cases)

| Code | Type | Lang | Dur | Aspect | Creator | Summary & Source |
| --- | --- | --- | --- | --- | --- | --- |
| K45-004 | `original` | `en` | 38s | 16:9 | @techhalla | [got early access to Kling 4.5 Preview and guys... this is pretty ins](https://x.com/techhalla/status/2131699904825184617) |
| K45-011 | `original` | `en` | 15s | 16:9 | @umesh_ai | [One of my first tries with Kling 4.5 Preview (Early access)](https://x.com/umesh_ai/status/2131292990962549182) |
| K45-026 | `original` | `en` | 26s | 16:9 | @DataChaz | [The exact kind of AI fight scene we want more of (26s)](https://x.com/DataChaz/status/2132573568601133361) |
| K45-031 | `original` | `en` | 10s | 16:9 | @gillesguerraz | [One of my first tries with Kling 4.5 Preview (Early access)](https://x.com/gillesguerraz/status/2131416055134216523) |
| K45-042 | `original` | `en` | 45s | 16:9 | @AngryTomtweets | [Kling 4.5 Preview is here! (45s)](https://x.com/AngryTomtweets/status/2132495663686623509) |
| K45-048 | `original` | `en` | 45s | 16:9 | @fAIkout | [Kling 4.5 brings your creative vision to life with exceptional promp](https://x.com/fAIkout/status/2131487967512584586) |
| K45-056 | `original` | `en` | 45s | 3:4 | @Shinebynous | [Kling 4.5 Dialogue & Audio Drama by @Shinebynous (45s)](https://x.com/Shinebynous/status/2132412046817779757) |
| K45-059 | `original` | `en` | 45s | 16:9 | @HowThingsWork_ | [Who gave Kling 4.5 Preview permission to go THIS hard?! (45s)](https://x.com/HowThingsWork_/status/2132506248192893261) |
| K45-062 | `original` | `ja` | 194s | 16:9 | @TechTalkNAVI | [Kling 4.5 Dialogue & Audio Drama by @TechTalkNAVI](https://x.com/TechTalkNAVI/status/2131543345554157882) |
| K45-064 | `original` | `en` | 45s | 16:9 | @alfariz220 | [One take. 45 seconds. No stitching. Just high-energy action, dynamic](https://x.com/alfariz220/status/2132516085077602610) |
| K45-073 | `original` | `en` | 45s | 16:9 | @HowThingsWork_ | [THE CAMERA WORK IS DOING THE MOST (45s)](https://x.com/HowThingsWork_/status/2132506250495627400) |
| K45-082 | `original` | `en` | 45s | 16:9 | @kicknost | [Kling 4.5 Preview Coming Soon to Renoise (45s)](https://x.com/kicknost/status/2132575149077762265) |
| K45-087 | `original` | `en` | 45s | 9:16 | @aiartmy | [She sings, Augustin plays, the whole jazz bar holds its breath](https://x.com/aiartmy/status/2132200848126001286) |
| K45-090 | `original` | `en` | 41s | 9:16 | @katsukokoisoai | [First test with @Kling_ai 4.5 Preview. This is wild (41s)](https://x.com/katsukokoisoai/status/2132164851141157151) |
| K45-098 | `original` | `en` | 45s | 16:9 | @iamrealsnow | [Kling 4.5 Preview launches first on Renoise (45s)](https://x.com/iamrealsnow/status/2132582159718433134) |
| K45-107 | `original` | `en` | 38s | 16:9 | @AlphaByPablo | [45 seconds in a single take turns AI video from stitching clips into](https://x.com/AlphaByPablo/status/2132366374760788215) |
| K45-137 | `method` | `en` | 14s | 9:16 | @meng_dagg695 | [Not having to commit to a full-resolution generation just to test an](https://x.com/meng_dagg695/status/2132509822230863892) |
| K45-155 | `method` | `en` | 49s | 4:3 | @pika_labs | [Kling 4.5 Preview is now on Pika (49s)](https://x.com/pika_labs/status/2132585411763634629) |
| K45-160 | `method` | `en` | 12s | 16:9 | @drzubi01 | [Not having to commit to a full-resolution generation just to test an](https://x.com/drzubi01/status/2132519123800432904) |
| K45-165 | `method` | `en` | 45s | 16:9 | @blackfalconsw | [Kling 4.5 Preview Coming Soon to Renoise (45s)](https://x.com/blackfalconsw/status/2132513479961772082) |
| K45-166 | `method` | `en` | 51s | 16:9 | @openclipsai | [Kling 4.5 Preview is coming to OpenClips (51s)](https://x.com/openclipsai/status/2132580285296546020) |
| K45-188 | `method` | `en` | 39s | 16:9 | @victorpfreitas | [Kling 4.5 Dialogue & Audio Drama by @victorpfreitas (39s)](https://x.com/victorpfreitas/status/2132510052766699946) |
| K45-189 | `method` | `en` | 20s | 16:9 | @LiamEtherson | [The new preview mode in Kling 4.5 Preview sounds genuinely useful](https://x.com/LiamEtherson/status/2132515310280257547) |
| K45-193 | `method` | `en` | 45s | 16:9 | @keren_studio | [She caught a falling star… and gave it to him (45s)](https://x.com/keren_studio/status/2132582618864783814) |
| K45-238 | `excerpt` | `ja` | 45s | 9:16 | @seisei_ai_1st | [[JA] Kling 4.5 Preview](https://x.com/seisei_ai_1st/status/2132296850141007900) |
| K45-242 | `excerpt` | `ja` | 45s | 16:9 | @masukarasulove | [Kling 4.5 Dialogue & Audio Drama by @masukarasulove](https://x.com/masukarasulove/status/2132322489770631409) |
| K45-247 | `excerpt` | `en` | 45s | 4:3 | @MayorKingAI | [My first video with Kling 4.5 Preview. I got early access, and so fa](https://x.com/MayorKingAI/status/2132224524632658042) |
| K45-249 | `excerpt` | `ja` | 45s | 16:9 | @boke_ai | [[JA] Kling 4.5 Preview 45s](https://x.com/boke_ai/status/2132287912515662115) |
| K45-270 | `excerpt` | `en` | 15s | 16:9 | @AIwithWania | [The audio side of AI video is finally getting more attention](https://x.com/AIwithWania/status/2132506297849307406) |
| K45-287 | `excerpt` | `zh` | 310s | 21:9 | @xiaohu | [Kling 4.5 Dialogue & Audio Drama by @xiaohu (310s)](https://x.com/xiaohu/status/2131625593888452885) |
| K45-292 | `excerpt` | `en` | 12s | 16:9 | @john_my07 | [Wait, up to 45 seconds of video with improved shot planning and audi](https://x.com/john_my07/status/2132507575845597536) |
| K45-310 | `excerpt` | `ja` | 45s | 16:9 | @jizomae | [[JA] Kling 4.5 Preview45SF](https://x.com/jizomae/status/2132242687067832374) |
| K45-316 | `excerpt` | `en` | 15s | 16:9 | @Strength04_X | [Kling 4.5 Preview is almost ready to join @dzine_ai (15s)](https://x.com/Strength04_X/status/2132511875715997741) |
| K45-322 | `excerpt` | `en` | 15s | 16:9 | @TaliaAariz | [Kling 4.5 Preview is coming up on @dzine_ai (15s)](https://x.com/TaliaAariz/status/2132509326648410191) |
| K45-325 | `excerpt` | `en` | 15s | 9:16 | @imMivra | [From a rough idea to a complete cinematic sequence (15s)](https://x.com/imMivra/status/2132513309849247958) |
| K45-329 | `excerpt` | `en` | 63s | 16:9 | @Kling_ai | [S-O-D-A. Serving looks, beats, and a little extra fizz (63s)](https://x.com/Kling_ai/status/2132520998549307525) |
| K45-335 | `excerpt` | `en` | 45s | 16:9 | @kraqvoid | [You asked for the 1874 flashback (45s)](https://x.com/kraqvoid/status/2131595703969583160) |
| K45-363 | `excerpt` | `en` | 30s | 16:9 | @BillyBoman_AI | [The dogs have unionised (30s)](https://x.com/BillyBoman_AI/status/2131391249831846118) |
| K45-376 | `excerpt` | `en` | 45s | 16:9 | @BillyBoman_AI | [Never bring a gun to a Mountain Dew fight (45s)](https://x.com/BillyBoman_AI/status/2131419641683534125) |
| K45-382 | `excerpt` | `en` | 45s | 21:9 | @ivnways | [I think AI action videos just got a whole lot more interesting!](https://x.com/ivnways/status/2132502651413938526) |
| K45-406 | `excerpt` | `zh` | 45s | 3:4 | @mmlong8 | [Kling 4.5 Dialogue & Audio Drama by @mmlong8 (45s)](https://x.com/mmlong8/status/2131291660206432408) |
| K45-421 | `excerpt` | `en` | 45s | 16:9 | @BillyBoman_AI | [Your cat doesn’t give a shit about your deadline (45s)](https://x.com/BillyBoman_AI/status/2131390771420950752) |
| K45-431 | `excerpt` | `en` | 20s | 16:9 | @Vivienn1145 | [Kling 4.5 Preview might be a big release for anyone working with AI](https://x.com/Vivienn1145/status/2132509867353182382) |
| K45-447 | `excerpt` | `zh` | 6s | 16:9 | @tuturetom | [Kling 4.5 Dialogue & Audio Drama by @tuturetom (6s)](https://x.com/tuturetom/status/2132528509461635299) |
| K45-448 | `excerpt` | `es` | 101s | 16:9 | @jafivet | [Kling 4.5 Dialogue & Audio Drama by @jafivet (101s)](https://x.com/jafivet/status/2132447301675233290) |
| K45-449 | `excerpt` | `en` | 45s | 16:9 | @opener_ai | [Kling 4.5 is finally public! Can’t wait to see what everyone creates](https://x.com/opener_ai/status/2132500518140535006) |
| K45-452 | `excerpt` | `en` | 20s | 16:9 | @VictoriaBlddd | [45 seconds in one generation and improved control over shot sequence](https://x.com/VictoriaBlddd/status/2132511318888657338) |
| K45-458 | `excerpt` | `en` | 45s | 16:9 | @itamkio | [ENCORE · 45 seconds, one prompt, one generation. Kling 4.5 Preview](https://x.com/itamkio/status/2131787516118515994) |
| K45-467 | `excerpt` | `en` | 45s | 16:9 | @MaxCasu | [Skeleton Music Video (45s)](https://x.com/MaxCasu/status/2132571278041358471) |
| K45-503 | `excerpt` | `en` | 45s | 9:16 | @LuThe2nd | [First real test with Kling 4.5 (45s)](https://x.com/LuThe2nd/status/2132577221768548633) |
| K45-506 | `excerpt` | `en` | 15s | 16:9 | @munzxsdv | [AI video isn't just about making things look good anymore (15s)](https://x.com/munzxsdv/status/2132512313974677567) |
| K45-519 | `excerpt` | `en` | 15s | 16:9 | @MrsOliviA__ | [What interests me about Kling 4.5 Preview is the audio upgrade](https://x.com/MrsOliviA__/status/2132514089964626021) |
| K45-522 | `excerpt` | `en` | 15s | 16:9 | @Aryankhan12_ | [Next up on @dzine_ai: Kling 4.5 Preview (15s)](https://x.com/Aryankhan12_/status/2132512416739086712) |
| K45-545 | `excerpt` | `en` | 18s | 16:9 | @Hwypanda | [The subtle character expressions in Kling 4.5 Preview are particular](https://x.com/Hwypanda/status/2132516794737057841) |
| K45-547 | `excerpt` | `en` | 51s | 9:16 | @Grace490544 | [(Dec 14, 2026) Kling 4.5 Preview: up to 45 seconds in one generation](https://x.com/Grace490544/status/2132583007009779864) |
| K45-549 | `excerpt` | `ja` | 26s | 16:9 | @aokidavid149029 | [[JA] kling4.5 preview](https://x.com/aokidavid149029/status/2132517309998915640) |
| K45-552 | `excerpt` | `en` | 45s | 16:9 | @lscape_ai | [Flippity floppity tralala! (45s)](https://x.com/lscape_ai/status/2132521316045689142) |

### Commercial, Ads & Product (69 cases)

| Code | Type | Lang | Dur | Aspect | Creator | Summary & Source |
| --- | --- | --- | --- | --- | --- | --- |
| K45-001 | `original` | `en` | 30s | 1:1 | @axultan | [GPT-6.3 Astra + Higgsfield Kling 4.5 is definitely my favorite workf](https://x.com/axultan/status/2132538020817711615) |
| K45-003 | `original` | `en` | 45s | 16:9 | @IamEmily2050 | [Kling 4.5 preview (45s)](https://x.com/IamEmily2050/status/2132223767879569417) |
| K45-008 | `original` | `en` | 45s | 16:9 | @YaseenK7212 | [Kling 4.5 Preview really said "casual flex." (45s)](https://x.com/YaseenK7212/status/2132511396319404219) |
| K45-009 | `original` | `en` | 45s | 16:9 | @HeyZoyaKhan | [The Little Cat Who Saved a Baby, created with Kling 4.5 Preview](https://x.com/HeyZoyaKhan/status/2131389333542449289) |
| K45-012 | `original` | `en` | 45s | 16:9 | @IamEmily2050 | [My first test with Kling 4.5 preview (45s)](https://x.com/IamEmily2050/status/2131397988937506943) |
| K45-017 | `original` | `en` | 44s | 16:9 | @n__deborah | [Kling 4.5 Preview woke up and decided to flex on everyone (44s)](https://x.com/n__deborah/status/2132499637143732538) |
| K45-018 | `original` | `en` | 45s | 16:9 | @VermaAakash3 | [STOP THINKING IN 5-SECOND CLIPS. AI VIDEO IS READY FOR MORE](https://x.com/VermaAakash3/status/2132439002951426152) |
| K45-020 | `original` | `en` | 45s | 16:9 | @GlitterPixely | [Kling 4.5 Preview test - Typography (45s)](https://x.com/GlitterPixely/status/2132486054884122638) |
| K45-021 | `original` | `en` | 45s | 16:9 | @IamEmily2050 | [Kling 4.5 preview (45s)](https://x.com/IamEmily2050/status/2131738668889247793) |
| K45-024 | `original` | `en` | 30s | 1:1 | @aiIgnatius | [Kling 4.5 Preview Prompt Share (30s)](https://x.com/aiIgnatius/status/2131774813974696376) |
| K45-025 | `original` | `en` | 45s | 9:16 | @ozansihay | [This result genuinely surprised me (45s)](https://x.com/ozansihay/status/2131635028056490172) |
| K45-037 | `original` | `en` | 45s | 16:9 | @plasm0 | [Kling 4.5 FREESTYLING? (45s)](https://x.com/plasm0/status/2132137848446804431) |
| K45-039 | `original` | `ja` | 45s | 16:9 | @kraqvoid | [[JA] Kling 4.5 Preview](https://x.com/kraqvoid/status/2131290559100920036) |
| K45-047 | `original` | `en` | 45s | 16:9 | @minchoi | [AI just made this animated short in a single generation (45s)](https://x.com/minchoi/status/2132517559983276157) |
| K45-052 | `original` | `en` | 45s | 21:9 | @Aura_lixx | [Kling 4.5 Preview, those facial expressions are doing TOO MUCH.​](https://x.com/Aura_lixx/status/2132514310907977910) |
| K45-054 | `original` | `en` | 45s | 3:4 | @Shinebynous | [KLING 4.5 PREVIEW \| EARLY ACCESS (45s)](https://x.com/Shinebynous/status/2131506685080486106) |
| K45-057 | `original` | `en` | 45s | 16:9 | @steftranquillin | [Honestly what end of year we have ! So many models to test ! And one](https://x.com/steftranquillin/status/2131425184020099537) |
| K45-060 | `original` | `ja` | 30s | 1:1 | @tanabe_fragm | [[JA] Kling 4.5 Preview](https://x.com/tanabe_fragm/status/2131698571703730203) |
| K45-069 | `original` | `en` | 45s | 16:9 | @Goodmanprotocol | [Testing the power of Kling 4.5 Preview - pushing cinematic AI video](https://x.com/Goodmanprotocol/status/2132544359795146935) |
| K45-070 | `original` | `ja` | 45s | 4:3 | @not_fukuda | [Kling 4.5 Commercial & Product Showcase by @not_fukuda](https://x.com/not_fukuda/status/2132037800031838630) |
| K45-075 | `original` | `zh` | 45s | 3:4 | @OLDPANN | [Kling 4.5 Commercial & Product Showcase by @OLDPANN (45s)](https://x.com/OLDPANN/status/2131320189375627514) |
| K45-080 | `original` | `en` | 45s | 1:1 | @growthjmz | [watch her hands (45s)](https://x.com/growthjmz/status/2132522411799036290) |
| K45-085 | `original` | `ja` | 45s | 16:9 | @akiyoshisan | [[JA] Kling 4.5 Preview 11080p480p](https://x.com/akiyoshisan/status/2132401960242516136) |
| K45-089 | `original` | `en` | 45s | 16:9 | @DataChaz | [Look at this aerial sequence (45s)](https://x.com/DataChaz/status/2132573634372006237) |
| K45-094 | `original` | `en` | 15s | 4:3 | @heyitskevinai | [f*ck it, i'm dropping the exact workflow behind this ai ugc ad for F](https://x.com/heyitskevinai/status/2132504916359102539) |
| K45-095 | `original` | `pt` | 36s | 16:9 | @kairogen_ai | [Kling 4.5 Commercial & Product Showcase by @kairogen_ai (36s)](https://x.com/kairogen_ai/status/2132574179333419468) |
| K45-097 | `original` | `en` | 45s | 16:9 | @Tec_Ethan | [I had a pretty wild idea. For once, the model didn't make me fight f](https://x.com/Tec_Ethan/status/2132517278357037104) |
| K45-100 | `original` | `zh` | 211s | 9:16 | @aigewu | [Kling 4.5 Commercial & Product Showcase by @aigewu (211s)](https://x.com/aigewu/status/2131543497035653360) |
| K45-103 | `original` | `ja` | 45s | 16:9 | @not_fukuda | [[JA] Kling 4.5 Preview](https://x.com/not_fukuda/status/2131712699348234246) |
| K45-112 | `original` | `en` | 45s | 16:9 | @ahmetmertugrul | [War Video with Kling 4.5 Preview (45s)](https://x.com/ahmetmertugrul/status/2132531954213921013) |
| K45-113 | `original` | `en` | 45s | 16:9 | @Irvan_Br | [Watch until the very end. You won't regret it (45s)](https://x.com/Irvan_Br/status/2132519797183373667) |
| K45-114 | `original` | `ja` | 45s | 4:3 | @not_fukuda | [[JA] 1Kling 4.5 Preview1080p45](https://x.com/not_fukuda/status/2132518057340002592) |
| K45-126 | `method` | `en` | 15s | 16:9 | @dftyuon | [Being able to test a scene in 480p before spending more on the final](https://x.com/dftyuon/status/2132503749881139389) |
| K45-158 | `method` | `en` | 45s | 16:9 | @eva_morgan_ai | [Who said motion graphics had to be boring?! This is absolutely next](https://x.com/eva_morgan_ai/status/2132507222060229073) |
| K45-161 | `method` | `en` | 15s | 16:9 | @PocketScreenAI | [SD2 vs Kling 4.5 (15s)](https://x.com/PocketScreenAI/status/2131818490566996196) |
| K45-176 | `method` | `zh` | 45s | 16:9 | @derek_wall90176 | [Kling 4.5 Commercial & Product Showcase by @derek_wall90176 (45s)](https://x.com/derek_wall90176/status/2131429545807126750) |
| K45-177 | `method` | `en` | 45s | 16:9 | @maxjean__ | [my first generation with Kling 4.5 and I think its dogwater compared](https://x.com/maxjean__/status/2132513363091476708) |
| K45-179 | `method` | `zh` | 45s | 16:9 | @Nutllwhy | [Kling 4.5 Commercial & Product Showcase by @Nutllwhy (45s)](https://x.com/Nutllwhy/status/2132548687339704538) |
| K45-181 | `method` | `zh` | 45s | 16:9 | @Nutllwhy | [Kling 4.5 Commercial & Product Showcase by @Nutllwhy (45s)](https://x.com/Nutllwhy/status/2132554534027452583) |
| K45-206 | `excerpt` | `en` | 35s | 1:1 | @qavhel | [did not expect kling 4.5 to be this far ahead in animation](https://x.com/qavhel/status/2132540001959501993) |
| K45-211 | `excerpt` | `en` | 30s | 16:9 | @atulkumarzz | [Wait, don’t ask me what editing software I used just yet. This speed](https://x.com/atulkumarzz/status/2131725515145060701) |
| K45-214 | `excerpt` | `en` | 42s | 16:9 | @xmliisu | [This is Kling 4.5 Preview. watching 42 seconds of neon-line neighbor](https://x.com/xmliisu/status/2131797976766963834) |
| K45-215 | `excerpt` | `en` | 40s | 16:9 | @Agonyframe | [THANK YOU KLING 4.5 I LOVE YOU MORE THAN MY MOM <333 (40s)](https://x.com/Agonyframe/status/2132524307993804834) |
| K45-245 | `excerpt` | `en` | 45s | 16:9 | @AIwithkhan | [4.5 is the model, and 45 seconds is the sweet spot (45s)](https://x.com/AIwithkhan/status/2132463366933209200) |
| K45-279 | `excerpt` | `en` | 45s | 16:9 | @LudovicCreator | ["Dad? Say something." (45s)](https://x.com/LudovicCreator/status/2132188893336183266) |
| K45-283 | `excerpt` | `en` | 45s | 16:9 | @ozansihay | [One image. One prompt. A 45-second mini film (45s)](https://x.com/ozansihay/status/2132551658794074185) |
| K45-314 | `excerpt` | `en` | 30s | 16:9 | @Ryorugg | [I wanted to see if AI could animate a traditional Chinese ink painti](https://x.com/Ryorugg/status/2132580162466124087) |
| K45-318 | `excerpt` | `en` | 22s | 1:1 | @starmexxx | [this is f*cking insane (22s)](https://x.com/starmexxx/status/2132573230858719489) |
| K45-345 | `excerpt` | `en` | 15s | 9:16 | @ismanewells | [ok this isn't fair (15s)](https://x.com/ismanewells/status/2132578010704286010) |
| K45-362 | `excerpt` | `ja` | 62s | 9:16 | @akiyoshisan | [[JA] Kling 4.5 Preview 345](https://x.com/akiyoshisan/status/2131960762503762295) |
| K45-364 | `excerpt` | `en` | 45s | 16:9 | @JohnnyWang8802 | [Kling 4.5 Preview is getting ridiculous (45s)](https://x.com/JohnnyWang8802/status/2131713673182040396) |
| K45-365 | `excerpt` | `en` | 16s | 1:1 | @sammy_capital | [this is the anime you wish you grew up with. and AI made ALL of it](https://x.com/sammy_capital/status/2132574369230553560) |
| K45-367 | `excerpt` | `en` | 29s | 16:9 | @0xcarlisle | [told my agent to test kling 4.5 with hy dodging fud (29s)](https://x.com/0xcarlisle/status/2132581920781312215) |
| K45-370 | `excerpt` | `en` | 15s | 1:1 | @0xKapri | [If you want to make your own manga, watch this (15s)](https://x.com/0xKapri/status/2132579984736768136) |
| K45-371 | `excerpt` | `en` | 30s | 1:1 | @gnzzalo_ | [my manga skills peaked at stick figures. so this is a pretty big upg](https://x.com/gnzzalo_/status/2132519728002240706) |
| K45-375 | `excerpt` | `en` | 30s | 1:1 | @robrtcode | [I TURNED MY FRIEND INTO AN ANIME SWORDSMAN (30s)](https://x.com/robrtcode/status/2132518418935132510) |
| K45-381 | `excerpt` | `en` | 15s | 21:9 | @theSosiKevin | [Would you watch an entire anime made with this? (15s)](https://x.com/theSosiKevin/status/2132583262463881306) |
| K45-407 | `excerpt` | `en` | 30s | 1:1 | @nrqa__ | [switched to Higgsfield Kling 4.5 for anime after days on happywan an](https://x.com/nrqa__/status/2132518032576758163) |
| K45-426 | `excerpt` | `en` | 45s | 1:1 | @ronixtec | [a full night race, created with GPT-6.3 Astra and brought to life by](https://x.com/ronixtec/status/2132580765951304185) |
| K45-439 | `excerpt` | `en` | 30s | 9:16 | @Jenny_MommaLion | [This is @Kling_ai 4.0, same prompt as the 4.5 version, except this u](https://x.com/Jenny_MommaLion/status/2132574166037721461) |
| K45-481 | `excerpt` | `en` | 45s | 16:9 | @timmyversal | [Testing Kling 4.5 Preview out on @higgsfield with just a simple prom](https://x.com/timmyversal/status/2132555205023760467) |
| K45-482 | `excerpt` | `en` | 12s | 9:16 | @jizomae | [Which way did your eyes go first? (12s)](https://x.com/jizomae/status/2132578856439800181) |
| K45-485 | `excerpt` | `en` | 45s | 1:1 | @crea_dei | [the tea got cold. the colossus got split in half (45s)](https://x.com/crea_dei/status/2132573181668098322) |
| K45-491 | `excerpt` | `en` | 45s | 16:9 | @BestAIGamesX | [Kling 4.5 Preview is insane (45s)](https://x.com/BestAIGamesX/status/2132509167420371439) |
| K45-499 | `excerpt` | `en` | 45s | 16:9 | @Lets_Jessi | [I was fully prepared for AI gibberish... but the text is actually re](https://x.com/Lets_Jessi/status/2132498185742594466) |
| K45-525 | `excerpt` | `en` | 12s | 1:1 | @clayul | [LOOK AT THE MANGA PAGE FIRST. THEN PRESS PLAY (12s)](https://x.com/clayul/status/2132521233115672941) |
| K45-528 | `excerpt` | `en` | 45s | 16:9 | @bellaiwmvt | [Kling 4.5 anime test Day 2 This time I did a 45s gen. Volume on. Jus](https://x.com/bellaiwmvt/status/2132578623836365066) |
| K45-529 | `excerpt` | `en` | 15s | 21:9 | @gridzzle | [GPT-6.3 Astra + Higgsfield Kling 4.5 are on another level when it co](https://x.com/gridzzle/status/2132584440824205604) |
| K45-534 | `excerpt` | `en` | 12s | 1:1 | @Marko_Poly | [Watch the back foot right before the board leaves the ground. That’s](https://x.com/Marko_Poly/status/2132521213205377062) |

### Image-to-Video & Keyframes (165 cases)

| Code | Type | Lang | Dur | Aspect | Creator | Summary & Source |
| --- | --- | --- | --- | --- | --- | --- |
| K45-002 | `original` | `en` | 45s | 16:9 | @miilesus | [There has never been a lip-sync model this good. The song lyrics are](https://x.com/miilesus/status/2131785424183996543) |
| K45-007 | `original` | `ja` | 60s | 3:4 | @wtry1102 | [[JA] Kling 4.5 Preview VS HappyWan](https://x.com/wtry1102/status/2132395163838541876) |
| K45-014 | `original` | `en` | 24s | 1:1 | @sulfursz | [how to turn a manga page into anime with GPT-6.3 Astra + Higgsfield](https://x.com/sulfursz/status/2132538983020409120) |
| K45-015 | `original` | `ja` | 45s | 16:9 | @IntLab0000 | [[JA] Test (Kling 4.5 preview)](https://x.com/IntLab0000/status/2132209683473784872) |
| K45-016 | `original` | `ja` | 45s | 16:9 | @VRGSKtaQwz7ECBb | [[JA] Kling 4.5 Preview](https://x.com/VRGSKtaQwz7ECBb/status/2131922105113727141) |
| K45-019 | `original` | `ja` | 41s | 16:9 | @studio_oneroom | [[JA] Kling 4.5 Preview](https://x.com/studio_oneroom/status/2131594380238623141) |
| K45-028 | `original` | `zh` | 16s | 1:1 | @CuiMao | [Kling 4.5 Image-to-Video Keyframe Demo by @CuiMao (16s)](https://x.com/CuiMao/status/2132569283519742094) |
| K45-032 | `original` | `ja` | 102s | 16:9 | @wtry1102 | [[JA] Kling 4.5 Preview× GPT-6.3 Astra](https://x.com/wtry1102/status/2131905596303810816) |
| K45-033 | `original` | `en` | 29s | 4:3 | @neviannn | [here's how to make an anime fight scene that actually holds together](https://x.com/neviannn/status/2132558285769150746) |
| K45-034 | `original` | `en` | 45s | 9:16 | @JohnnyWang8802 | [What will humanity remember when Mars becomes home? (45s)](https://x.com/JohnnyWang8802/status/2131514529595179445) |
| K45-036 | `original` | `ja` | 46s | 16:9 | @yuuuki_ai | [[JA] Kling 4.5](https://x.com/yuuuki_ai/status/2132449544701186158) |
| K45-040 | `original` | `ja` | 45s | 16:9 | @neco1751662 | [[JA] Kling 4.5 Preview 1080p](https://x.com/neco1751662/status/2131544167985856896) |
| K45-041 | `original` | `en` | 45s | 16:9 | @ClaraOnAI | [There has never been a lip-sync model this good. The song lyrics are](https://x.com/ClaraOnAI/status/2132000528095916095) |
| K45-049 | `original` | `ja` | 45s | 16:9 | @333mic999 | [[JA] KlingAI @Kling_ai](https://x.com/333mic999/status/2132045591496782287) |
| K45-050 | `original` | `ja` | 45s | 16:9 | @ICO_AIvideo | [[JA] Kling 4.5 Preview @Kling_ai](https://x.com/ICO_AIvideo/status/2132500078338416964) |
| K45-051 | `original` | `ja` | 30s | 9:16 | @ai_mitosan | [[JA] Christmas, My Way](https://x.com/ai_mitosan/status/2132013671597621678) |
| K45-061 | `original` | `en` | 60s | 21:9 | @TapNow_AI | [TapNow is the global first launch for Kling 4.5 Preview! (60s)](https://x.com/TapNow_AI/status/2132502138848780772) |
| K45-063 | `original` | `ja` | 45s | 16:9 | @nanat_anna | [[JA] AI12/15](https://x.com/nanat_anna/status/2132428749169987803) |
| K45-071 | `original` | `ja` | 85s | 16:9 | @TechTalkNAVI | [[JA] THE NIGHT SHIFT ―](https://x.com/TechTalkNAVI/status/2131339040901472663) |
| K45-072 | `original` | `en` | 15s | 9:16 | @ethanorbe | [spent way too long tonight just rerunning shots for fun (15s)](https://x.com/ethanorbe/status/2132577705317060823) |
| K45-083 | `original` | `ja` | 69s | 16:9 | @akiyoshisan | [[JA] Kling 4.5 Preview 4.0 1080p](https://x.com/akiyoshisan/status/2131357027209445542) |
| K45-084 | `original` | `ja` | 78s | 9:16 | @akiyoshisan | [[JA] Kling 4.5 Preview 145](https://x.com/akiyoshisan/status/2131599862621999368) |
| K45-086 | `original` | `ja` | 44s | 16:9 | @makeryinc | [[JA] John W @PocketScreenAI AI Kling 4.5](https://x.com/makeryinc/status/2132412585450627299) |
| K45-088 | `original` | `ja` | 45s | 16:9 | @wtry1102 | [[JA] Kling 4.5 Preview 45](https://x.com/wtry1102/status/2131698537620713853) |
| K45-092 | `original` | `ja` | 45s | 9:16 | @SLT_OFFICIAL_JP | [[JA] 145AI1](https://x.com/SLT_OFFICIAL_JP/status/2131957940454408210) |
| K45-102 | `original` | `ja` | 35s | 1:1 | @SLT_OFFICIAL_JP | [Kling 4.5 Image-to-Video Keyframe Demo by @SLT_OFFICIAL_JP](https://x.com/SLT_OFFICIAL_JP/status/2132367543390351774) |
| K45-104 | `original` | `en` | 45s | 16:9 | @WanderingC76 | [There has never been a lip-sync model this good. The song lyrics are](https://x.com/WanderingC76/status/2132107291407360241) |
| K45-106 | `original` | `en` | 45s | 16:9 | @MartinSzerment | [45 seconds in a single pass, with audio, means no more stitching fou](https://x.com/MartinSzerment/status/2132490122708787336) |
| K45-109 | `original` | `zh` | 45s | 16:9 | @hbzanclub | [Kling 4.5 Image-to-Video Keyframe Demo by @hbzanclub (45s)](https://x.com/hbzanclub/status/2132370000564584808) |
| K45-110 | `original` | `en` | 34s | 16:9 | @CurieuxExplorer | [Who knew table football could feel this intense? (34s)](https://x.com/CurieuxExplorer/status/2132582651844346200) |
| K45-111 | `original` | `en` | 45s | 1:1 | @artimindArt | [An 80s-style harbour robot that splits a tidal wave with its arms, a](https://x.com/artimindArt/status/2132574906759909530) |
| K45-116 | `original` | `en` | 25s | 16:9 | @ForAllaNov | [Generated from a single image and a text prompt in Kling 4.5 Preview](https://x.com/ForAllaNov/status/2132488530177986695) |
| K45-117 | `method` | `ja` | 45s | 16:9 | @akuai33 | [[JA] Kling 4.5 x Astra 6.3](https://x.com/akuai33/status/2132032184437637246) |
| K45-119 | `method` | `ja` | 30s | 16:9 | @studio_oneroom | [[JA] Kling 4.5 Preview](https://x.com/studio_oneroom/status/2132265824295756112) |
| K45-121 | `method` | `ja` | 30s | 16:9 | @studio_oneroom | [[JA] Kling 4.5 Preview](https://x.com/studio_oneroom/status/2131910919844479285) |
| K45-123 | `method` | `en` | 37s | 1:1 | @D_studioproject | [How far can we push AI generated anime fight scenes? (37s)](https://x.com/D_studioproject/status/2132509219450765490) |
| K45-128 | `method` | `ja` | 45s | 16:9 | @Ryuki_Yano | [[JA] Kling 4.5 Preview1080p](https://x.com/Ryuki_Yano/status/2132435655686869422) |
| K45-132 | `method` | `en` | 45s | 21:9 | @PocketScreenAI | [Astra 6.3+Kling 4.5 1080p: Building scenes with 45s of room is just](https://x.com/PocketScreenAI/status/2132491099260489867) |
| K45-139 | `method` | `ja` | 55s | 16:9 | @KEETY2591756 | [[JA] Kling 4.5 Preview](https://x.com/KEETY2591756/status/2132206536638533999) |
| K45-140 | `method` | `ja` | 50s | 16:9 | @boke_ai | [[JA] Midjourney v9 × Kling 4.5 × Seedaudio 1.5](https://x.com/boke_ai/status/2132447785152917518) |
| K45-142 | `method` | `ja` | 45s | 16:9 | @h64g_ | [[JA] Kling 4.5 Preview #KlingAI @Kling_ai](https://x.com/h64g_/status/2131305945875759151) |
| K45-147 | `method` | `ja` | 45s | 16:9 | @ai_nove | [[JA] Astra 6.3 + Kling 4.5 480p 45](https://x.com/ai_nove/status/2132534393541697935) |
| K45-148 | `method` | `ja` | 45s | 16:9 | @os_shim | [[JA] Kling 4.5](https://x.com/os_shim/status/2131281035514310771) |
| K45-154 | `method` | `en` | 30s | 9:16 | @garlotic | [THE MOVEMENT IS THE WHOLE POINT (30s)](https://x.com/garlotic/status/2132545184030425293) |
| K45-162 | `method` | `ja` | 45s | 16:9 | @yarakashiyama_ | [Kling 4.5 Image-to-Video Keyframe Demo by @yarakashiyama_](https://x.com/yarakashiyama_/status/2132578967760826493) |
| K45-164 | `method` | `zh` | 45s | 1:1 | @derek_wall90176 | [Kling 4.5 Image-to-Video Keyframe Demo by @derek_wall90176 (45s)](https://x.com/derek_wall90176/status/2131259526561325362) |
| K45-169 | `method` | `en` | 20s | 21:9 | @GLOBALCENTER14 | [I’ve tested the "first and last frame" mode in the Kling 4.5 preview](https://x.com/GLOBALCENTER14/status/2132528572434653549) |
| K45-170 | `method` | `ja` | 64s | 16:9 | @RockzAiLab | [[JA] GPT-Astra 6.3 × Higgsfield Kling 4.5](https://x.com/RockzAiLab/status/2132564503888044247) |
| K45-173 | `method` | `ja` | 45s | 9:16 | @kapiaijp | [Kling 4.5 Image-to-Video Keyframe Demo by @kapiaijp](https://x.com/kapiaijp/status/2131589088213873054) |
| K45-178 | `method` | `en` | 6s | 16:9 | @OpenDesignDevs | [Day 0 support for Kling 4.5 Preview on OpenDesign (6s)](https://x.com/OpenDesignDevs/status/2132529037063159884) |
| K45-180 | `method` | `en` | 45s | 16:9 | @jojoosol | [Kling 4.5 x Astra 6.3 (45s)](https://x.com/jojoosol/status/2132553033146065036) |
| K45-182 | `method` | `ja` | 30s | 16:9 | @SLT_OFFICIAL_JP | [[JA] AIKling 4.5 Preview](https://x.com/SLT_OFFICIAL_JP/status/2132305752748679360) |
| K45-184 | `method` | `ja` | 15s | 1:1 | @CHIBIKURO_QnQ | [Kling 4.5 Image-to-Video Keyframe Demo by @CHIBIKURO_QnQ](https://x.com/CHIBIKURO_QnQ/status/2132584344699228197) |
| K45-190 | `method` | `en` | 45s | 1:1 | @artimindArt | [Fire vs wind on a school rooftop at sunset, and the fist stops one c](https://x.com/artimindArt/status/2132582917154963639) |
| K45-191 | `method` | `en` | 36s | 16:9 | @jojoosol | [Kling 4.5 x Astra 6.3 test (36s)](https://x.com/jojoosol/status/2132581354638643409) |
| K45-196 | `method` | `en` | 45s | 16:9 | @1stLight_Ai | [My first little test with Kling 4.5 x 6.3 Astra featuring my OCs. Pr](https://x.com/1stLight_Ai/status/2132584500911882517) |
| K45-205 | `excerpt` | `ja` | 45s | 16:9 | @aiehon_aya | [Kling 4.5 Image-to-Video Keyframe Demo by @aiehon_aya](https://x.com/aiehon_aya/status/2132022689724579897) |
| K45-207 | `excerpt` | `en` | 25s | 1:1 | @madmadhere | [manga pages on the bottom, anime on top. GPT-6.3 Astra + Higgsfield](https://x.com/madmadhere/status/2132493513162182793) |
| K45-219 | `excerpt` | `tr` | 45s | 16:9 | @ozansihay | [Kling 4.5 Image-to-Video Keyframe Demo by @ozansihay (45s)](https://x.com/ozansihay/status/2131491657639956927) |
| K45-232 | `excerpt` | `ja` | 45s | 16:9 | @boke_ai | [[JA] Kling 4.5 Preview](https://x.com/boke_ai/status/2131361898549633480) |
| K45-235 | `excerpt` | `ja` | 18s | 3:4 | @IntLab0000 | [[JA] Test (Kling 4.5 Preview)](https://x.com/IntLab0000/status/2131319489405018184) |
| K45-236 | `excerpt` | `en` | 25s | 1:1 | @Omaofweb3 | [finally got to experiment with GPT-6.3 Astra and Higgsfield Kling 4](https://x.com/Omaofweb3/status/2132585580663919057) |
| K45-241 | `excerpt` | `ja` | 45s | 16:9 | @ABCkenji | [[JA] kling 4.5 Preview](https://x.com/ABCkenji/status/2132070398510699000) |
| K45-243 | `excerpt` | `ja` | 44s | 16:9 | @mi7_crypto | [[JA] Kling 4.5 Preview](https://x.com/mi7_crypto/status/2132248313370230797) |
| K45-246 | `excerpt` | `ja` | 66s | 3:4 | @IntLab0000 | [[JA] Test (Kling 4.5 Preview + GPT-6.3 Astra)](https://x.com/IntLab0000/status/2131494859966157072) |
| K45-250 | `excerpt` | `en` | 33s | 16:9 | @jerrod_lew | [Holy hell, Kling 4.5 Preview is looking insane (33s)](https://x.com/jerrod_lew/status/2131492523864683001) |
| K45-251 | `excerpt` | `en` | 20s | 1:1 | @0xRhinoX | [WTF. GPT-6.3 Astra drew one frame and Higgsfield Kling 4.5 turned it](https://x.com/0xRhinoX/status/2132511152617775115) |
| K45-253 | `excerpt` | `ja` | 45s | 16:9 | @studio_oneroom | [[JA] Kling 4.5 Preview](https://x.com/studio_oneroom/status/2131734090449916152) |
| K45-255 | `excerpt` | `en` | 20s | 1:1 | @0xOrionVega | [what the f*ck… i got emotional over a rusty robot i made from one fr](https://x.com/0xOrionVega/status/2132512990993797475) |
| K45-258 | `excerpt` | `ja` | 45s | 21:9 | @towya_aillust | [[JA] Kling 4.5 Preview](https://x.com/towya_aillust/status/2131335251310121240) |
| K45-261 | `excerpt` | `ja` | 45s | 9:16 | @punkuma_ai | [[JA] Kling 4.5 Preview](https://x.com/punkuma_ai/status/2132355167332769860) |
| K45-265 | `excerpt` | `zh` | 45s | 16:9 | @anglina0514 | [Kling 4.5 Image-to-Video Keyframe Demo by @anglina0514 (45s)](https://x.com/anglina0514/status/2132398739734356076) |
| K45-267 | `excerpt` | `ja` | 45s | 16:9 | @towya_aillust | [[JA] Kling 4.5 Preview](https://x.com/towya_aillust/status/2131318867758825869) |
| K45-268 | `excerpt` | `en` | 45s | 16:9 | @ChrisGwinnLA | [Open Portal: Live Action Redux (45s)](https://x.com/ChrisGwinnLA/status/2131795993519939658) |
| K45-271 | `excerpt` | `ja` | 45s | 16:9 | @ai_animer | [[JA] Kling 4.5 Preview](https://x.com/ai_animer/status/2132337785923346558) |
| K45-273 | `excerpt` | `ja` | 57s | 3:4 | @seiiiiiiiiiiru | [[JA] Kling 4.5 Preview!!](https://x.com/seiiiiiiiiiiru/status/2132492359388811564) |
| K45-275 | `excerpt` | `en` | 22s | 1:1 | @alextalksai | [ok i genuinely didn't expect higgsfield Kling 4.5 to generate a mini](https://x.com/alextalksai/status/2132566868363776301) |
| K45-277 | `excerpt` | `en` | 45s | 9:16 | @Noor_ul_ain43 | [Kling is back at the SOTA level! turning a single reference image](https://x.com/Noor_ul_ain43/status/2131744930301432105) |
| K45-286 | `excerpt` | `ja` | 41s | 16:9 | @DeepForest_Inc | [[JA] PRKling 4.5 Preview4.0](https://x.com/DeepForest_Inc/status/2132217422669300224) |
| K45-290 | `excerpt` | `ja` | 30s | 16:9 | @hiromi_sound | [[JA] Kling 4.5 Preview…](https://x.com/hiromi_sound/status/2132474192562094302) |
| K45-293 | `excerpt` | `en` | 45s | 1:1 | @charlenehtz | [ZERO edits. not one (45s)](https://x.com/charlenehtz/status/2132513931407065197) |
| K45-295 | `excerpt` | `ja` | 45s | 9:16 | @seisei_ai_1st | [[JA] Kling 4.5Pollo AIHappyWan](https://x.com/seisei_ai_1st/status/2132400354734317575) |
| K45-305 | `excerpt` | `ja` | 45s | 16:9 | @hiromi_sound | [[JA] Midjourney V9Kling 4.5 Preview45](https://x.com/hiromi_sound/status/2132445080174907503) |
| K45-309 | `excerpt` | `en` | 30s | 16:9 | @opener_ai | [Kling 4.5 Preview @Kling_ai (30s)](https://x.com/opener_ai/status/2132013361030103531) |
| K45-317 | `excerpt` | `ja` | 45s | 16:9 | @Ryuki_Yano | [[JA] Kling 4.5 Preview 1AI](https://x.com/Ryuki_Yano/status/2132350809811882124) |
| K45-319 | `excerpt` | `en` | 30s | 1:1 | @naldzyul | [i gave it one manga page and didn't touch anything after (30s)](https://x.com/naldzyul/status/2132517041269875128) |
| K45-321 | `excerpt` | `ja` | 45s | 16:9 | @IntLab0000 | [[JA] Test (Kling 4.5 Preview + GPT-6.3 Astra)](https://x.com/IntLab0000/status/2132512632410431659) |
| K45-324 | `excerpt` | `en` | 33s | 1:1 | @leilamakes | [WARNING: do not let Higgsfield Kling 4.5 near your manga pages](https://x.com/leilamakes/status/2132521910009237640) |
| K45-327 | `excerpt` | `en` | 30s | 1:1 | @deanwperkins | [WE MIGHT BE LOOKING AT THE GREATEST ANIME MAKER IN HISTORY HOLY SH*T](https://x.com/deanwperkins/status/2132519964590678322) |
| K45-330 | `excerpt` | `en` | 30s | 1:1 | @saidstetic | [this was a still drawing 10 minutes ago (30s)](https://x.com/saidstetic/status/2132578295837303174) |
| K45-331 | `excerpt` | `ja` | 46s | 16:9 | @FalconG_J | [[JA] GPT-6.3 Astra](https://x.com/FalconG_J/status/2131740563082977762) |
| K45-341 | `excerpt` | `en` | 44s | 16:9 | @YapayZekaSerisi | [45-Second Anime Fight Test (44s)](https://x.com/YapayZekaSerisi/status/2132564960748433773) |
| K45-342 | `excerpt` | `ja` | 41s | 16:9 | @FalconG_J | [[JA] GPT-6.3 Astra](https://x.com/FalconG_J/status/2131953012046446854) |
| K45-351 | `excerpt` | `en` | 44s | 16:9 | @andresvandal | [Red Riding Hood doesn't fight (44s)](https://x.com/andresvandal/status/2132574801764155660) |
| K45-353 | `excerpt` | `en` | 20s | 1:1 | @wandermist | [I gave GPT-6.3 Astra one idea and it drew me a manga page, then hand](https://x.com/wandermist/status/2132584862657736997) |
| K45-355 | `excerpt` | `ja` | 45s | 16:9 | @DiDiDi0045 | [[JA] Kling 4.5 Preview](https://x.com/DiDiDi0045/status/2132428111757402141) |
| K45-356 | `excerpt` | `ja` | 45s | 16:9 | @ai_Tyler_no_bu | [[JA] Kling 4.5 Preview](https://x.com/ai_Tyler_no_bu/status/2132406953318265139) |
| K45-358 | `excerpt` | `en` | 30s | 16:9 | @Mechanismo0 | [I can't say I'm the biggest anime fan, but this is so good](https://x.com/Mechanismo0/status/2132579221230715042) |
| K45-359 | `excerpt` | `ja` | 43s | 16:9 | @ryo05m | [[JA] 45 Kling 4.5 Preview](https://x.com/ryo05m/status/2132319901083914476) |
| K45-366 | `excerpt` | `ja` | 46s | 16:9 | @FalconG_J | [[JA] GPT-6.3 Astra](https://x.com/FalconG_J/status/2132228405408280614) |
| K45-368 | `excerpt` | `ja` | 46s | 16:9 | @FalconG_J | [[JA] GPT-6.3 Astra 5](https://x.com/FalconG_J/status/2132091144796557511) |
| K45-372 | `excerpt` | `ja` | 45s | 16:9 | @h64g_ | [[JA] Kling 4.5 Preview](https://x.com/h64g_/status/2131585686700798318) |
| K45-374 | `excerpt` | `ja` | 35s | 1:1 | @sarasara_aiart | [[JA] Kling 4.5 PreviewHiggsfield](https://x.com/sarasara_aiart/status/2132520069792186865) |
| K45-377 | `excerpt` | `zh` | 37s | 16:9 | @joshesye | [Kling 4.5 Image-to-Video Keyframe Demo by @joshesye (37s)](https://x.com/joshesye/status/2132514495331520601) |
| K45-379 | `excerpt` | `en` | 45s | 1:1 | @aripratama293 | [Everyone who challenged Lightning eventually gave up (45s)](https://x.com/aripratama293/status/2132581285222867015) |
| K45-380 | `excerpt` | `en` | 45s | 1:1 | @arceyul | [I didn't touch a SINGLE frame of this (45s)](https://x.com/arceyul/status/2132513905247244480) |
| K45-384 | `excerpt` | `zh` | 29s | 1:1 | @laizhi2001 | [Kling 4.5 Image-to-Video Keyframe Demo by @laizhi2001 (29s)](https://x.com/laizhi2001/status/2132498545714532482) |
| K45-386 | `excerpt` | `en` | 45s | 16:9 | @VxRender | [Humanity built its own monster (45s)](https://x.com/VxRender/status/2132575569489309966) |
| K45-387 | `excerpt` | `en` | 29s | 1:1 | @HeyThani | [GPT-6.3 Astra made this in 6 minutes using Higgsfield Kling 4.5 Prev](https://x.com/HeyThani/status/2132506573205315975) |
| K45-389 | `excerpt` | `en` | 45s | 16:9 | @RyuPixelAi | [A tiny flying machine, a whole world of possibilities (45s)](https://x.com/RyuPixelAi/status/2132581907149865363) |
| K45-390 | `excerpt` | `en` | 37s | 16:9 | @joshesye | [Valkyrie of the Starry Vault (37s)](https://x.com/joshesye/status/2132513563063501110) |
| K45-391 | `excerpt` | `en` | 43s | 16:9 | @FutureVibesAi | [You can cancel the journey. You can’t cancel her plans (43s)](https://x.com/FutureVibesAi/status/2132576004099154332) |
| K45-393 | `excerpt` | `en` | 15s | 21:9 | @CHAO2U_AI | [Done before the pizza gets cold. GPT-6.3 Astra + Higgsfield Kling 4](https://x.com/CHAO2U_AI/status/2132581047082909706) |
| K45-394 | `excerpt` | `ko` | 30s | 16:9 | @hmmmmmm1458 | [[KO] GPT-6.3 Astra + KLING 4.5](https://x.com/hmmmmmm1458/status/2132552222168990097) |
| K45-396 | `excerpt` | `ja` | 126s | 16:9 | @Toshi_nyaruo_AI | [[JA] [PR] Kling 4.5 Preview](https://x.com/Toshi_nyaruo_AI/status/2132318240022176227) |
| K45-398 | `excerpt` | `ja` | 45s | 21:9 | @ai_Tyler_no_bu | [[JA] Kling 4.5 Preview](https://x.com/ai_Tyler_no_bu/status/2132407008871805296) |
| K45-399 | `excerpt` | `en` | 45s | 16:9 | @Arvin010717 | [Zero dialogue. Just screaming engines, blind hairpin drifts, headlig](https://x.com/Arvin010717/status/2132580662251339877) |
| K45-403 | `excerpt` | `ja` | 45s | 16:9 | @poruru_ai | [[JA] Kling 4.5 Preview45](https://x.com/poruru_ai/status/2132518498081657014) |
| K45-408 | `excerpt` | `ja` | 45s | 16:9 | @KEETY2591756 | [[JA] Kling 4.5 Preview](https://x.com/KEETY2591756/status/2132500884760486032) |
| K45-409 | `excerpt` | `ja` | 30s | 1:1 | @szounft | [[JA] GPT-6.3 AstraHiggsfield Kling 4.5](https://x.com/szounft/status/2132502591322116155) |
| K45-410 | `excerpt` | `ja` | 45s | 9:16 | @HanaPetalAI | [[JA] Kling 4.5 Preview145](https://x.com/HanaPetalAI/status/2132120676282904821) |
| K45-413 | `excerpt` | `en` | 45s | 16:9 | @whorange__ | [He only wanted the beach ball (45s)](https://x.com/whorange__/status/2132574598453473297) |
| K45-415 | `excerpt` | `en` | 42s | 1:1 | @carlaarodrigzz | [a lazy cat's whole war against a robot vacuum, drawn as a manga page](https://x.com/carlaarodrigzz/status/2132581020105142626) |
| K45-420 | `excerpt` | `zh` | 45s | 16:9 | @joshesye | [Kling 4.5 Image-to-Video Keyframe Demo by @joshesye (45s)](https://x.com/joshesye/status/2132512062266134988) |
| K45-424 | `excerpt` | `en` | 45s | 1:1 | @cesargomz29 | [every new anime world starts with a single idea, and this one became](https://x.com/cesargomz29/status/2132583453225095463) |
| K45-427 | `excerpt` | `ja` | 15s | 1:1 | @szounft | [[JA] GPT-6.3 AstraHiggsfield Kling 4.5](https://x.com/szounft/status/2132537952354074705) |
| K45-428 | `excerpt` | `en` | 45s | 16:9 | @CurieuxExplorer | [Some dreams are built, not born (45s)](https://x.com/CurieuxExplorer/status/2132578193593037298) |
| K45-429 | `excerpt` | `en` | 45s | 16:9 | @VxRender | [That's a rather aggressive way to end a siege (45s)](https://x.com/VxRender/status/2132583319216722395) |
| K45-432 | `excerpt` | `zh` | 45s | 16:9 | @nanyuan0412 | [Kling 4.5 Image-to-Video Keyframe Demo by @nanyuan0412 (45s)](https://x.com/nanyuan0412/status/2132520492133122230) |
| K45-433 | `excerpt` | `zh` | 42s | 16:9 | @Juntaohello | [Kling 4.5 Image-to-Video Keyframe Demo by @Juntaohello (42s)](https://x.com/Juntaohello/status/2132510071439704259) |
| K45-440 | `excerpt` | `en` | 45s | 16:9 | @crea_dei | [she lost her lyre, then played one note from inside the monster](https://x.com/crea_dei/status/2132578941353484728) |
| K45-445 | `excerpt` | `en` | 32s | 1:1 | @annepando | [how many people would guess this started as one drawing? (32s)](https://x.com/annepando/status/2132573301583294480) |
| K45-446 | `excerpt` | `en` | 45s | 16:9 | @darkhourspd | [The animation / anime industry is cooked (45s)](https://x.com/darkhourspd/status/2132577490388525458) |
| K45-453 | `excerpt` | `ja` | 15s | 1:1 | @CHIBIKURO_QnQ | [[JA] GPT-6.3 Astra + Higgsfield Kling 4.5](https://x.com/CHIBIKURO_QnQ/status/2132547587287003407) |
| K45-454 | `excerpt` | `ja` | 45s | 16:9 | @sac_smartai | [Kling 4.5 Image-to-Video Keyframe Demo by @sac_smartai](https://x.com/sac_smartai/status/2132430409883693335) |
| K45-457 | `excerpt` | `ja` | 15s | 1:1 | @szounft | [[JA] GPT-6.3 AstraHiggsfield Kling 4.51](https://x.com/szounft/status/2132550189273751669) |
| K45-459 | `excerpt` | `ja` | 46s | 16:9 | @FalconG_J | [[JA] GPT-6.3 Astra3](https://x.com/FalconG_J/status/2132229569784828127) |
| K45-460 | `excerpt` | `ja` | 15s | 1:1 | @CHIBIKURO_QnQ | [[JA] GPT-6.3 Astra + Higgsfield Kling 4.5](https://x.com/CHIBIKURO_QnQ/status/2132567382099214623) |
| K45-461 | `excerpt` | `ja` | 45s | 16:9 | @pawfect_ai | [[JA] Kling 4.5 Preview](https://x.com/pawfect_ai/status/2131430364203917676) |
| K45-464 | `excerpt` | `ja` | 46s | 16:9 | @FalconG_J | [[JA] AI GPT-6.3 Astra](https://x.com/FalconG_J/status/2132417079806673086) |
| K45-465 | `excerpt` | `en` | 45s | 1:1 | @maxwell_lenoir | [I asked GPT-6.3 Astra for one black and white manga page and let Hig](https://x.com/maxwell_lenoir/status/2132582134238085417) |
| K45-466 | `excerpt` | `en` | 15s | 16:9 | @Ava_Sterling_Ai | [Imagine describing a scene in one sentence and letting the model fig](https://x.com/Ava_Sterling_Ai/status/2132510652921168368) |
| K45-471 | `excerpt` | `ja` | 45s | 16:9 | @ryo05m | [[JA] Kling 4.5 Preview](https://x.com/ryo05m/status/2132506157604577626) |
| K45-474 | `excerpt` | `en` | 45s | 21:9 | @yourtarundabas | [Wait… this is text-to-video? (45s)](https://x.com/yourtarundabas/status/2132570275611128209) |
| K45-476 | `excerpt` | `en` | 45s | 16:9 | @Beau_0x | [Made an opening scene for my mahjong game using Kling 4.5 on @higgsf](https://x.com/Beau_0x/status/2132559896440643672) |
| K45-477 | `excerpt` | `en` | 45s | 16:9 | @Gwsubsa | [That street basketball energy is (45s)](https://x.com/Gwsubsa/status/2132575278736306551) |
| K45-479 | `excerpt` | `en` | 45s | 16:9 | @shirawiggles | [The Last Princess of Nowhere: Episode 2, "The Escape" (45s)](https://x.com/shirawiggles/status/2132573691817193668) |
| K45-480 | `excerpt` | `en` | 45s | 16:9 | @miakasaackerman | [GPT-6.3 Astra + Higgsfield Kling 4.5 kept this cat the same cat for](https://x.com/miakasaackerman/status/2132579370661462386) |
| K45-484 | `excerpt` | `en` | 22s | 4:3 | @shirawiggles | [I described a scene to GPT-6.3 Astra. It planned the shots, designed](https://x.com/shirawiggles/status/2132581787180130578) |
| K45-494 | `excerpt` | `en` | 7s | 3:4 | @zioshere | ["GPT-6.3 Astra made this in 6 minutes using Higgsfield Kling 4.5 Pre](https://x.com/zioshere/status/2132404805154783359) |
| K45-496 | `excerpt` | `zh` | 45s | 21:9 | @2cjxo | [Kling 4.5 Image-to-Video Keyframe Demo by @2cjxo (45s)](https://x.com/2cjxo/status/2132045362919838158) |
| K45-498 | `excerpt` | `en` | 15s | 16:9 | @Aira368 | [Imagine describing a scene in one sentence and letting the model fig](https://x.com/Aira368/status/2132504525772673306) |
| K45-507 | `excerpt` | `zh` | 71s | 9:16 | @Liyuecuihbe | [Kling 4.5 Image-to-Video Keyframe Demo by @Liyuecuihbe (71s)](https://x.com/Liyuecuihbe/status/2131545575195881610) |
| K45-511 | `excerpt` | `en` | 45s | 1:1 | @artimindArt | [90s anime grain, a hover-scooter chase through the rain, and not one](https://x.com/artimindArt/status/2132574023288594602) |
| K45-513 | `excerpt` | `ja` | 15s | 1:1 | @CHIBIKURO_QnQ | [[JA] GPT-6.3 Astra + Higgsfield Kling 4.5](https://x.com/CHIBIKURO_QnQ/status/2132584550182408583) |
| K45-518 | `excerpt` | `en` | 40s | 1:1 | @larwick | [from manga panels to anime with GPT-6.3 Astra + Higgsfield Kling 4.5](https://x.com/larwick/status/2132511948960862465) |
| K45-521 | `excerpt` | `en` | 29s | 1:1 | @varnakis | [GPT-6.3 Astra made this in 6 minutes using Higgsfield Kling 4.5 Prev](https://x.com/varnakis/status/2132511931332501889) |
| K45-530 | `excerpt` | `en` | 45s | 16:9 | @Mingde_Yao | [This is what happens when you let a comic book come to life](https://x.com/Mingde_Yao/status/2132512049859264747) |
| K45-532 | `excerpt` | `ja` | 35s | 16:9 | @neko_shacho0808 | [[JA] Kling 4.5 Preview 35MV](https://x.com/neko_shacho0808/status/2132555387480195127) |
| K45-536 | `excerpt` | `en` | 45s | 1:1 | @artimindArt | [A raincoat that turns into a cape made of night sky, just to save on](https://x.com/artimindArt/status/2132585324081500201) |
| K45-538 | `excerpt` | `en` | 45s | 1:1 | @artimindArt | [Slowed down the last three strides because I couldn't believe the ra](https://x.com/artimindArt/status/2132584562333020367) |
| K45-539 | `excerpt` | `en` | 45s | 16:9 | @keneth_ai | [Manga page in, anime out. GPT-6.3 Astra + Higgsfield Kling 4.5, and](https://x.com/keneth_ai/status/2132583406454153616) |
| K45-540 | `excerpt` | `en` | 15s | 21:9 | @TernakAI1122 | [SPACE WAR — powered by GPT-6.3 Astra + Higgsfield Kling 4.5. A power](https://x.com/TernakAI1122/status/2132583839012905248) |
| K45-543 | `excerpt` | `en` | 45s | 16:9 | @TernakAI1122 | [HEART OF THE ABYSS — created with GPT-6.3 Astra + Higgsfield Kling 4](https://x.com/TernakAI1122/status/2132582492368683257) |
| K45-544 | `excerpt` | `en` | 45s | 16:9 | @crea_dei | [it froze time on her. she kept dancing anyway (45s)](https://x.com/crea_dei/status/2132582608970338600) |

### Comparisons & Benchmarks (48 cases)

| Code | Type | Lang | Dur | Aspect | Creator | Summary & Source |
| --- | --- | --- | --- | --- | --- | --- |
| K45-027 | `original` | `en` | 67s | 16:9 | @mxvdxn | [Having waaay much fun with Kling 4.5 Preview @Kling_ai (67s)](https://x.com/mxvdxn/status/2131932051725275436) |
| K45-046 | `original` | `en` | 45s | 16:9 | @Mr_AI01 | [It isn't just generating the action — it's making the camera work fo](https://x.com/Mr_AI01/status/2132496754608414953) |
| K45-053 | `original` | `en` | 45s | 16:9 | @AIBuzzNews | [Kling 4.5 just went from generating video to staging a full-blown ci](https://x.com/AIBuzzNews/status/2132492190572061176) |
| K45-065 | `original` | `en` | 45s | 16:9 | @plasm0 | [Kling 4.5 Preview - Infinite Improbability Drive Test (45s)](https://x.com/plasm0/status/2131894892901355572) |
| K45-068 | `original` | `en` | 45s | 21:9 | @siralexanderj | [Kling 4.5 Preview just dropped a reminder that AI video isn't slowin](https://x.com/siralexanderj/status/2132436855740317707) |
| K45-077 | `original` | `en` | 38s | 9:16 | @Jenny_MommaLion | [This is Kling 4.5 1080P! (38s)](https://x.com/Jenny_MommaLion/status/2132570422097125596) |
| K45-078 | `original` | `en` | 45s | 9:16 | @Dheepanratnam | [He was trying to open a walnut (45s)](https://x.com/Dheepanratnam/status/2132511148394045859) |
| K45-101 | `original` | `ja` | 30s | 16:9 | @Shiro_Bako_ai | [[JA] HappyWan](https://x.com/Shiro_Bako_ai/status/2131773451577004076) |
| K45-108 | `original` | `en` | 39s | 16:9 | @YaseenK7212 | [This butterfly POV is pure MAGIC (39s)](https://x.com/YaseenK7212/status/2132511406566097323) |
| K45-122 | `method` | `en` | 30s | 1:1 | @bozurik | [higgsfield kling 4.5 vs happywan, same animation prompt (30s)](https://x.com/bozurik/status/2132545757114699901) |
| K45-131 | `method` | `en` | 30s | 9:16 | @imvn_noir | [Kling 4.5 Preview vs HappyWan (30s)](https://x.com/imvn_noir/status/2131962154530255295) |
| K45-133 | `method` | `en` | 45s | 1:1 | @maxxmalist | [Kling 4.5 vs HappyWan (45s)](https://x.com/maxxmalist/status/2132527129053008337) |
| K45-134 | `method` | `ja` | 45s | 16:9 | @agi_aibusi | [[JA] ←Kling 4.5 Preview Kling 4.0→](https://x.com/agi_aibusi/status/2131947265002770815) |
| K45-135 | `method` | `en` | 65s | 16:9 | @FotachuARGUY | [ONEPIECE1202 BROOK VS IMU BEFORE TOEI (65s)](https://x.com/FotachuARGUY/status/2132583111636537487) |
| K45-146 | `method` | `ja` | 43s | 16:9 | @akuai33 | [[JA] TapNow x Kling4.5 Preview](https://x.com/akuai33/status/2132503621220872685) |
| K45-149 | `method` | `en` | 45s | 4:3 | @Ryan_blake_ai | [Your next animated battle scene might not need an animation studio](https://x.com/Ryan_blake_ai/status/2132507278687584681) |
| K45-153 | `method` | `ja` | 16s | 16:9 | @HanaPetalAI | [Kling 4.5 Model Comparison & Benchmark by @HanaPetalAI](https://x.com/HanaPetalAI/status/2131731123625685074) |
| K45-157 | `method` | `ja` | 15s | 16:9 | @tanabe_fragm | [[JA] Kling 4.5 Preview](https://x.com/tanabe_fragm/status/2131703754953297998) |
| K45-163 | `method` | `ja` | 15s | 16:9 | @tanabe_fragm | [[JA] Kling 4.5 PreviewSeedance 2.5](https://x.com/tanabe_fragm/status/2131702819082141900) |
| K45-172 | `method` | `ja` | 30s | 9:16 | @Botan_cr | [[JA] AIPixVerse V7Seedance 2.5](https://x.com/Botan_cr/status/2132560947067932765) |
| K45-174 | `method` | `en` | 45s | 1:1 | @MaAyyoub | [one guy vs a mountain with eyes (45s)](https://x.com/MaAyyoub/status/2132583085380182416) |
| K45-183 | `method` | `ja` | 5s | 16:9 | @kanta13jp1 | [[JA] Kling 4.5 Preview4.5Kling 4.0](https://x.com/kanta13jp1/status/2131808473461727635) |
| K45-192 | `method` | `zh` | 45s | 16:9 | @atorias_5Y_ai | [Kling 4.5 Model Comparison & Benchmark by @atorias_5Y_ai (45s)](https://x.com/atorias_5Y_ai/status/2132490157005934823) |
| K45-194 | `method` | `ja` | 44s | 16:9 | @atorias_5Y_ai | [[JA] Kling 4.5 preview AI Animation test](https://x.com/atorias_5Y_ai/status/2132516978716037479) |
| K45-197 | `method` | `ja` | 14s | 4:3 | @HiromasaRanku | [Kling 4.5 Model Comparison & Benchmark by @HiromasaRanku](https://x.com/HiromasaRanku/status/2132521987788677150) |
| K45-198 | `method` | `en` | 45s | 16:9 | @kaoframes | [Kling 4.5 Preview is INSANE for animation (45s)](https://x.com/kaoframes/status/2132522289732436403) |
| K45-202 | `excerpt` | `ja` | 45s | 16:9 | @28inkya | [Kling 4.5 Model Comparison & Benchmark by @28inkya](https://x.com/28inkya/status/2131989481951756729) |
| K45-220 | `excerpt` | `en` | 30s | 1:1 | @thewahkeen | [love happywan but for anime it's kling 4.5 (30s)](https://x.com/thewahkeen/status/2132502253424554180) |
| K45-223 | `excerpt` | `en` | 45s | 16:9 | @lexx_aura | [ok Kling is so back (45s)](https://x.com/lexx_aura/status/2131800277359489059) |
| K45-230 | `excerpt` | `en` | 15s | 1:1 | @aytyen | [wait when did kling get this good at animation? (15s)](https://x.com/aytyen/status/2132543836908130619) |
| K45-252 | `excerpt` | `ja` | 22s | 16:9 | @sarasara_aiart | [[JA] Kling 4.5 Preview](https://x.com/sarasara_aiart/status/2132464785522659758) |
| K45-284 | `excerpt` | `en` | 25s | 1:1 | @aytyen | [tested Higgsfield Kling 4.5 against HappyWan on animation again бр](https://x.com/aytyen/status/2132507886777676095) |
| K45-299 | `excerpt` | `en` | 45s | 16:9 | @mxvdxn | [Got early access to "Kling 4.5 Preview" by @Kling_ai (45s)](https://x.com/mxvdxn/status/2131320303821140261) |
| K45-303 | `excerpt` | `en` | 12s | 9:16 | @patrickassale | [I’m currently testing Kling 4.5 Preview, and I tried your prompt. It](https://x.com/patrickassale/status/2131362529427247149) |
| K45-307 | `excerpt` | `en` | 30s | 16:9 | @lansenai | [Kling 4.5 seriously surprised me (30s)](https://x.com/lansenai/status/2132512155547361711) |
| K45-354 | `excerpt` | `ja` | 12s | 9:16 | @tanabe_fragm | [[JA] Kling 4.5 Preview](https://x.com/tanabe_fragm/status/2131704354558341344) |
| K45-361 | `excerpt` | `zh` | 33s | 16:9 | @ohmyjosh_ai | [Kling 4.5 Model Comparison & Benchmark by @ohmyjosh_ai (33s)](https://x.com/ohmyjosh_ai/status/2132017001287843893) |
| K45-378 | `excerpt` | `en` | 15s | 16:9 | @Mayz1169 | [AI animation just leveled up! Kling 4.5 Preview is coming to Renoise](https://x.com/Mayz1169/status/2132514302888407142) |
| K45-397 | `excerpt` | `en` | 30s | 16:9 | @NigelWatsonTFTC | [A couple of days ago I did a Happywan test comparing it with K4 and](https://x.com/NigelWatsonTFTC/status/2131356321056178414) |
| K45-441 | `excerpt` | `en` | 93s | 16:9 | @aiuaiu921910 | [HappyWanAfter all those insanely cool MJ + Kling 4.5 animations with](https://x.com/aiuaiu921910/status/2132575461108863116) |
| K45-442 | `excerpt` | `en` | 27s | 16:9 | @GMKriStar | [Same, but Kling 4.5 with no references (27s)](https://x.com/GMKriStar/status/2132519968772116952) |
| K45-451 | `excerpt` | `en` | 42s | 16:9 | @DataChaz | [Something else I noticed with Kling 4.5 Preview is how much more exp](https://x.com/DataChaz/status/2132573693230612954) |
| K45-470 | `excerpt` | `en` | 45s | 16:9 | @carolletta | [A sound-weaver, a cyborg seraph and a relic keeper versus the counci](https://x.com/carolletta/status/2132585708279742800) |
| K45-483 | `excerpt` | `en` | 12s | 3:4 | @DJmarbo | [45s clips aren't the hard part anymore—action continuity is](https://x.com/DJmarbo/status/2131693490098897300) |
| K45-509 | `excerpt` | `zh` | 19s | 16:9 | @JiangLiuer222 | [Kling 4.5 Model Comparison & Benchmark by @JiangLiuer222 (19s)](https://x.com/JiangLiuer222/status/2132106162430419329) |
| K45-510 | `excerpt` | `zh` | 45s | 16:9 | @Jiro_Dev | [Kling 4.5 Model Comparison & Benchmark by @Jiro_Dev (45s)](https://x.com/Jiro_Dev/status/2131396632856101076) |
| K45-516 | `excerpt` | `zh` | 45s | 16:9 | @esrhengwu | [Kling 4.5 Model Comparison & Benchmark by @esrhengwu (45s)](https://x.com/esrhengwu/status/2132516595692167409) |
| K45-524 | `excerpt` | `en` | 45s | 16:9 | @kate_osita_ | [Here's something I always look for when testing AI-generated scenes](https://x.com/kate_osita_/status/2132497107219366389) |

## License & Attribution

Every video and original prompt belongs to its respective X creator (credited and linked directly to the original X post; videos are never re-hosted). Our taxonomy, JSON schema, Markdown catalog, and Python starter script are licensed under **CC BY 4.0**.