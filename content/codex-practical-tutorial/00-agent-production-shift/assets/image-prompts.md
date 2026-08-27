# 00 导论配图 Prompt（只出稿，未生成）

风格：01 用 `character-card`；02–05 用 `tech-whiteboard`。  
图上不写 600 session / 600 亿 token。技术图主标签用英文，避免中文糊字。

---

## 01 封面 · character-card

用途：文首封面  
文件名：`01-cover-who-is-responsible.png`  
比例：16:9![[Pasted image 20260817230040.png]]

```
LAYOUT (top → bottom):
- TOP: handwritten bold Chinese title「AI 开始干活以后，人应该负责什么？」with a loose red underline doodle
- CENTER: one detailed character as the visual hero
- LEFT/RIGHT: 4 rounded photo-cards taped on with yellow washi tape, each slightly rotated
- BOTTOM: handwritten takeaway「它只会满足你。做完不是做成。」

CHARACTER: A calm East Asian man in his 30s, short black hair, glasses, wearing a cream knit sweater and dark trousers. He sits at a wooden desk. Behind him, three glowing laptop screens show busy agent chat windows — one coding a UI, one debugging, one running tests — like a tiny team. His expression is not excited; it is slightly tired and clear-eyed. In his right hand he holds a red sticky note that says「先停」. His left hand is pressing a notebook closed, as if refusing to let the work keep expanding. Warm indoor light, paper texture on skin and clothes, not a 3D render, not cyberpunk.

CARDS (around character):
- Card 1: checkbox icon + label「只会满足你」
- Card 2: warning triangle + label「像模像样」
- Card 3: brake icon + label「人来把关」
- Card 4: four-leaf clover + label「先判断」

DECORATIONS: one red hand-drawn arrow pointing from the busy screens to the「先停」note; gold star stickers; a coffee cup doodle; a small plant; yellow washi tape on each card; one 4-star rating scribble in the corner

BACKGROUND: warm ivory paper (# look like aged notebook), visible paper grain, faint grid like a planner, not flat solid color, not dark, not neon tech
```

---

## 02 交付链 · tech-whiteboard

用途：插在「产品从来不只是代码」  
文件名：`02-delivery-is-a-chain.png`  
比例：16:9

```
TITLE (top center, bold): Delivery Is a Chain
SUBTITLE (small English only): Coding is only the middle slice

LAYOUT (direction): left → right main chain, one highlighted middle node

NODES:
- Node 1: Discover, role: find the real problem, icon: magnifying glass, fill: soft pastel pink, sub-label: who hurts
- Node 2: Choose Goal, role: pick the mountain, icon: flag, fill: macaron purple, sub-label: do / don't
- Node 3: Design, role: form a plan, icon: pencil and paper, fill: soft pastel blue, sub-label: tradeoffs
- Node 4: Execute, role: the only slice Agent makes cheap, icon: laptop, fill: macaron yellow, sub-label: write / run / patch
- Node 5: Check, role: see if it is really done, icon: clipboard, fill: macaron green, sub-label: real use
- Node 6: Ship, role: give it to users, icon: paper plane, fill: soft pastel blue, sub-label: in the world
- Node 7: Feedback, role: learn and steer, icon: looping arrow, fill: macaron pink, sub-label: continue / stop

CONNECTIONS: solid dark-blue arrows left to right, each labeled in English: find → decide → plan → build → prove → release → learn. One dashed arrow from Feedback back to Choose Goal, labeled steer

PARTITIONS: a light gray dashed box around Nodes 1-3 labeled Intent; a yellow dashed box around Node 4 only labeled Cheap Slice; a light gray dashed box around Nodes 5-7 labeled Proof

DECORATIONS: a small mountain doodle above Choose Goal; a red annotation arrow pointing at Execute saying "fast here"; a tiny warning star on Execute

ANNOTATIONS: next to Execute: "complete-looking work"; next to Check: "green tests ≠ done"

BOTTOM: The chain stays. Only the middle got cheaper.

STYLE: hand-drawn whiteboard, rounded rectangles, macaron fills, lots of whitespace, no photos, no neon, no hex codes on the image, spell every English word exactly and legibly
```

图上唯一文字（逐字照写）：
`Delivery Is a Chain` / `Coding is only the middle slice` / `Discover` / `who hurts` / `Choose Goal` / `do / don't` / `Design` / `tradeoffs` / `Execute` / `write / run / patch` / `Check` / `real use` / `Ship` / `in the world` / `Feedback` / `continue / stop` / `Intent` / `Cheap Slice` / `Proof` / `find` / `decide` / `plan` / `build` / `prove` / `release` / `learn` / `steer` / `fast here` / `complete-looking work` / `green tests ≠ done` / `The chain stays. Only the middle got cheaper.`

---

## 03 三种接口 · tech-whiteboard

用途：插在「你去把活做掉」  
文件名：`03-from-answer-to-action.png`  
比例：16:9

```
TITLE (top center, bold): From Answer to Action
SUBTITLE: The interface changed, not just the model

LAYOUT (direction): three columns left → right, each column a vertical mini-flow

NODES:
- Col A Node 1: You Ask, role: human still owns the thread, icon: speech bubble, fill: soft pastel pink, sub-label: question
- Col A Node 2: It Answers, role: text / snippet / advice, icon: document, fill: soft pastel blue, sub-label: copy-paste
- Col B Node 1: You Describe, role: intent in natural language, icon: waving hand, fill: macaron purple, sub-label: vibe
- Col B Node 2: It Generates, role: big chunk of work, icon: magic wand, fill: soft pastel blue, sub-label: look and tweak
- Col C Node 1: Read Project, role: software starts acting, icon: folder, fill: macaron green, sub-label: state + tools
- Col C Node 2: Finish a Slice, role: edit / run / check, icon: play button, fill: macaron yellow, sub-label: multi-step

CONNECTIONS: solid arrows down inside each column, labeled ask→answer / describe→generate / read→finish. No arrow between columns; a small red annotation arrow under column C labeled "the cheap climb"

PARTITIONS: dashed box around column A labeled Chat; dashed box around column B labeled Vibe Coding; dashed box around column C labeled Desktop Agent

DECORATIONS: a tiny keyboard doodle under Chat; a spark doodle under Vibe Coding; a robot-hand doodle under Desktop Agent; one red arrow under Desktop Agent

ANNOTATIONS: under Chat: "info gets cheaper"; under Vibe Coding: "feel if it is right"; under Desktop Agent: "go do the work"

BOTTOM: From give me an answer to go finish this job.

STYLE: hand-drawn whiteboard, rounded rectangles, macaron fills, lots of whitespace, no photos, no neon, no hex codes on the image, spell every English word exactly and legibly
```

图上唯一文字（逐字照写）：
`From Answer to Action` / `The interface changed, not just the model` / `You Ask` / `question` / `It Answers` / `copy-paste` / `You Describe` / `vibe` / `It Generates` / `look and tweak` / `Read Project` / `state + tools` / `Finish a Slice` / `multi-step` / `Chat` / `Vibe Coding` / `Desktop Agent` / `ask→answer` / `describe→generate` / `read→finish` / `the cheap climb` / `info gets cheaper` / `feel if it is right` / `go do the work` / `From give me an answer to go finish this job.`

---

## 04 三面 vs 五处 · tech-whiteboard

用途：插在「做完不是做成」开头  
文件名：`04-done-is-not-made.png`  
比例：16:9

```
TITLE (top center, bold): Done ≠ Made
SUBTITLE: Agent can execute the surfaces. Humans hold the gates.

LAYOUT (direction): two big partitions side by side

NODES (left, Agent surfaces):
- L1: Product, role: add a feature, icon: layout blocks, fill: soft pastel blue, sub-label: structure / path
- L2: Tech, role: patch logic, icon: stacked layers, fill: macaron purple, sub-label: architecture
- L3: Market, role: push a direction, icon: megaphone, fill: macaron pink, sub-label: who / why now

NODES (right, human gates):
- R1: Goal, role: should we do this, icon: compass, fill: macaron yellow, sub-label: pick the bet
- R2: Translate, role: write the boundary, icon: two boxes, fill: soft pastel blue, sub-label: do / don't / done
- R3: Verify, role: real evidence, icon: stamp, fill: macaron green, sub-label: not just green tests
- R4: Organize, role: keep the whole connected, icon: links, fill: macaron purple, sub-label: state / gates
- R5: Feedback, role: steer or stop, icon: stop-go lights, fill: macaron pink, sub-label: after launch

CONNECTIONS: solid arrows down the left column labeled it will do this. Solid arrows down the right column labeled you must hold this. One dashed arrow from left block to right block labeled "complete ≠ correct". One red annotation arrow from L1 to R2 labeled "fits now?"

PARTITIONS: left dashed box labeled Agent Can Do; right dashed box labeled Humans Must Hold

DECORATIONS: a smiling checkbox doodle on the left; a red brake doodle on the right; one gold star on Goal

ANNOTATIONS: left: "it only tries to please you"; right: "judge before you let it run"

BOTTOM: Execution is enough. That is not the same as made.

STYLE: hand-drawn whiteboard, rounded rectangles, macaron fills, lots of whitespace, no photos, no neon, no hex codes on the image, spell every English word exactly and legibly
```

图上唯一文字（逐字照写）：
`Done ≠ Made` / `Agent can execute the surfaces. Humans hold the gates.` / `Product` / `structure / path` / `Tech` / `architecture` / `Market` / `who / why now` / `Goal` / `pick the bet` / `Translate` / `do / don't / done` / `Verify` / `not just green tests` / `Organize` / `state / gates` / `Feedback` / `after launch` / `it will do this` / `you must hold this` / `complete ≠ correct` / `fits now?` / `Agent Can Do` / `Humans Must Hold` / `it only tries to please you` / `judge before you let it run` / `Execution is enough. That is not the same as made.`

---

## 05 四问 · tech-whiteboard

用途：插在「先问四句」  
文件名：`05-four-questions.png`  
比例：16:9

```
TITLE (top center, bold): Four Questions First
SUBTITLE: Ask these before you let it please you

LAYOUT (direction): 2x2 grid, then a bottom takeaway bar

NODES:
- Q1: Who sets the goal?, role: stop if the model filled it in, icon: question mark on a flag, fill: macaron yellow, sub-label: Goal + Translate
- Q2: What can be handed off?, role: only bounded, checkable work, icon: handshake, fill: soft pastel blue, sub-label: Organize + Activate
- Q3: What evidence is done?, role: running / pretty / green is not enough, icon: stamp, fill: macaron green, sub-label: Verify
- Q4: Who owns failure?, role: no owner = no division of labor, icon: nameplate, fill: macaron pink, sub-label: Feedback + Duty

CONNECTIONS: no sequential process arrows. A thin dashed loop around all four labeled one checklist. One red annotation arrow into Q1 labeled "if the model guessed, stop"

PARTITIONS: one dashed box around all four nodes labeled Before You Say Go

DECORATIONS: a small red stop-hand doodle near Q1; a tiny checkbox row under the grid; one gold star on Q3

ANNOTATIONS: under Q3: "green tests are a signal"; under Q4: "someone must watch the market"

BOTTOM: Judge first. Then let it work.

STYLE: hand-drawn whiteboard, rounded rectangles, macaron fills, lots of whitespace, no photos, no neon, no hex codes on the image, spell every English word exactly and legibly
```

图上唯一文字（逐字照写）：
`Four Questions First` / `Ask these before you let it please you` / `Who sets the goal?` / `Goal + Translate` / `What can be handed off?` / `Organize + Activate` / `What evidence is done?` / `Verify` / `Who owns failure?` / `Feedback + Duty` / `one checklist` / `if the model guessed, stop` / `Before You Say Go` / `green tests are a signal` / `someone must watch the market` / `Judge first. Then let it work.`
