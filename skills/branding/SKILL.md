---
name: branding
description: Use when a builder asks to rebrand, explore design directions or shape the look of their bitcoin or Lightning wallet, or says "Use the branding skill". Optional. Shows three brand directions on the builder's own screen in a clickable reveal. Changes nothing unless the builder chooses.
---

# Branding

Show the builder their wallet three new ways. Rebranding is optional. Never change their brand unless they choose a direction and say so.

## Voice

Short and direct. Plain words. No filler, no jokes, no emoji. Screen copy inside a direction may have its own voice.

## Before you start

1. Read `TWIBBIT.md` in the project root if it exists. Do not ask what it already answers.
2. Ask for one screenshot of the screen to rebrand, if you do not have one.
3. Ask in one message: what must stay (name, logo, colour), and any brand they admire. Then ask: "Please attach screenshots of the brands you like." Wait. If they have none, continue without them.
4. Look at the screenshots and say in a few lines which qualities you take from them, such as type size, spacing, card shape, light or dark, and buttons. Borrow qualities only. Never copy another brand's logo, artwork, set of colours, wording or layout.

## Carry decisions forward

Before writing anything, read `TWIBBIT.md`, and `DESIGN.md` if it exists.
- Use what the builder already agreed: wording under `## Copy`, the direction under `## Brand`, jobs under `## Jobs to be done` and fixes under `## UX review`. Do not replace an agreed choice. If you think it is wrong, say so as a finding and let the builder decide.
- If anything is listed under `## To confirm`, ask about it once, in one message, before you start. The builder may skip it.
- A fact nobody has confirmed stays unconfirmed. That includes every `[X]` and every claim about who can see something, what it costs, how long it takes or what the app is doing. Show it in [brackets] or with a "To confirm" label in mockups and pages. Never present it as agreed.
- When you save to `TWIBBIT.md`, list each open question once under `## To confirm`, starting with the skill's name ("UX review:", "Copy:", "Jobs to be done:" or "Branding:"), and mark the related line "(pending)". When the builder answers, update the line and remove the question.

## Design three directions

Make them far apart. Three colour swaps are not enough. Each has:
- a short name and one idea
- a palette, a type style, a logo or symbol treatment and imagery
- the builder's screen, with the same fields and the same facts, in this brand
- screen copy in its voice

Rules:
- Keep what the builder said must stay.
- Avoid the generic look: purple gradients, a default font everywhere, cards inside cards, icon tiles above every heading.
- Draw imagery as inline SVG. Do not copy another wallet's brand, artwork or wording.
- Use fonts already on common computers, with a fallback. No external fonts or images.
- In the three new directions, text must reach 4.5:1 contrast, or 3:1 for large text. Calculate it. Fix what fails. Show `today` as it really is, even where it fails, and name the failure in its notes.
- Do not invent facts about the wallet. Use "[X]" for unknown times and fees. Never promise safety.
- A headline must still tell the person which screen they are on.

## Build the reveal

Copy `reveal-template.html` to `brand-reveal-[app-name].html` in the project root and replace only the JSON in the `data` block.

| Field | What to write |
|---|---|
| `name` | Wallet name |
| `logo` | Optional. The builder's own logo as one inline `<svg>`. Use their file if they share it. If you redraw it from a picture, say so |
| `layout` | On `today` use `current`. On each direction use `cards` (soft cards), `glass` (frosted cards on a light or gradient `bg`) or `bold` (big header block). Make the three differ. Leave it out only when `art` carries the design. The logo shows on the three layouts, not on `current` |
| `today` | The current screen: `title`, `sub`, `note`, `fields` as [label, value], `button`, `theme`, and `notes`: up to three honest observations you can see in the screenshot |
| `questions` | Two gut choices, each with two `options` (`label`, `bg`, `color`) |
| `directions` | Exactly three: `name`, `idea`, `picks` (the option labels that point to it), the screen fields, `type`, `voice`, `theme` and `art` |
| `theme` | `bg`, `text`, `muted`, `accent`, `onAccent` as hex colours (`bg` may be a CSS gradient), `font`, optional `label` for field names when the accent is hard to read as text, and optional `button` and `buttonText` when the button is not in the accent colour, so `today` matches the real screen |
| `art` | One inline `<svg>` with `viewBox` and `preserveAspectRatio="xMaxYMin slice"`. Keep it to the right so text stays clear. No scripts, links or outside references |

Write every `<` in the JSON as the six characters `\u003c`. If your tool can open the page in a browser, click through it and check that no text overlaps the artwork. If it cannot, say it was not checked.

Write a plain message inside the page that shows if the script does not run: "If the buttons do not appear, open this file in your browser." Some previews show a still page. Say: "Refresh your Twibbit tab, then tap Home → Branding → Open. No tab open? Double click `twibbit-home.html`." Open it for them only if they ask and your tool can show a local HTML file. If it cannot, or you are not sure it worked, give the file link and say how to open it.

Then say: "Click through it. When one feels like you, copy the line at the end into the chat. Or keep your brand."

The reveal shows each direction beside the current screen, so `today` must be accurate.

## After the choice

Only when the builder says "I choose [name]":
1. Write `DESIGN.md` with the colours, type, symbol, voice and rules for use. If it exists, show the changes and ask before overwriting.
2. Add a `## Brand` heading to `TWIBBIT.md` with the direction name and update `Primary colour`.
3. Do not edit the app's code unless the builder asks.
4. Update Home.

If they keep their brand, record "Brand: kept" under `## Brand`, update Home and stop.

Finish with: "Next: check a screen in this brand. Type: Begin UX review."

## Keep Home up to date

`twibbit-home.html` is where the builder moves between skills. Every page has a Home button that opens it. Update Home before you send your message, every time you write your page, save the builder's choices or get an answer to an open question.
- If it does not exist, copy [`../interview/home-template.html`](../interview/home-template.html) to `twibbit-home.html` in the project root and fill all four tiles from `TWIBBIT.md`.
- Replace only the JSON in its `data` block. Keep the other tiles as they are.
- For your skill set `page` to the file you wrote, and set `status` to the first that fits:
  - `open`: your page is ready but the builder still has to choose something. This applies until they choose a direction or keep their brand.
  - `confirm`: any line under `## To confirm` starts with your skill's name.
  - `done`: neither of the above.
- Only one tile may be `recommended`. If no tile is `open`, give it to the next `new` tile. Otherwise give it to none.
- Copy the lines under `## To confirm` into `confirm`.

## Sources

- The reveal and its steps come from Twibbit's own brand mockups.
- Contrast limits: WCAG AA.
