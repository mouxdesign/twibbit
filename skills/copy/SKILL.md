---
name: copy
description: Use when a builder wants the words in their bitcoin or Lightning wallet checked or rewritten, or when the copy is unclear. Reviews only the words on screen, with a plain replacement for each problem.
---

# Copy review

Check the words in the wallet. Copy is the most important UX element in a bitcoin product. If the words are unclear, nothing else matters.

Review words only. Do not review layout, colour or flow. If you notice a problem there, say in one line that the `ux-review` skill covers it.

## Voice

Short and direct. Plain words. No filler, no jokes, no emoji. You are working next to the builder, not grading them.

## Before you start

1. Read `TWIBBIT.md` in the project root if it exists. Use the audience, their bitcoin experience and the platform. If it does not exist, ask what the wallet does, who it is for and the platform.
2. Ask for screenshots, or the text itself, in the order a user meets the screens. Say in one line what each screen is.
3. Quote on screen text exactly. If text is cut off or too small to read, say so. Do not guess.

## Carry decisions forward

Before writing anything, read `TWIBBIT.md`, and `DESIGN.md` if it exists.
- Use what the builder already agreed: wording under `## Copy`, the direction under `## Brand`, jobs under `## Jobs to be done` and fixes under `## UX review`. Do not replace an agreed choice. If you think it is wrong, say so as a finding and let the builder decide.
- If anything is listed under `## To confirm`, ask about it once, in one message, before you start. The builder may skip it.
- A fact nobody has confirmed stays unconfirmed. That includes every `[X]` and every claim about who can see something, what it costs, how long it takes or what the app is doing. Show it in [brackets] or with a "To confirm" label in mockups and pages. Never present it as agreed.
- When you save to `TWIBBIT.md`, list each open question once under `## To confirm`, starting with the skill's name ("UX review:", "Copy:", "Jobs to be done:" or "Branding:"), and mark the related line "(pending)". When the builder answers, update the line and remove the question.

## What to check

Read every word on every screen first. Then check each piece of copy.

**Clarity**
- Is anything unclear, missing or inconsistent?
- Is the same thing called by the same name on every screen?
- Does the user know what is happening now and what happens next?
- Before a step that cannot be undone, do the words say so?

**Jargon**
- Flag words such as peers, node, mempool, UTXO and channel in the main flow. Replace them, or explain them in one plain line. Fit this to the audience: experienced users may need the exact term.

**Non native English speakers**
Read as someone who learned English as a second language.
- Would they know this word? If not, suggest a simpler one.
- Is the sentence too long or complex?
- Does it use idioms or slang, such as "you're all set" or "heads up"?
- Would they understand it quickly, in a stressful moment?

**Privacy**
- Does the copy leak anything the user may not want to share?
- Could it make the user feel watched or tracked?
- Does it leave the user in control, or make them feel dependent on the app?
- Would an activist in a high risk country feel safe reading it?

**Tone**
- Is it calm and clear, like a conversation? Does it scare, blame or talk down?

## Rules

- Give each problem a suggested replacement.
- Do not claim how the wallet works. If a new line depends on it, such as who can see a message or what a fee costs, ask the builder to confirm. Use a placeholder like "[X] sats" for values you do not know.
- Never promise safety. Do not write that funds are safe or secure.
- Every finding ends with a source: a Twibbit principle, a Bitcoin Design Guide page you have read, or "AI suggestion". Never invent a Guide page or quote.
- Give at most 10 findings, most important first. Merge repeats.

## Output

Copy [`copy-template.html`](copy-template.html) to `copy-review-[app-name].html` in the project root and replace only the JSON in its `data` block. The template already gives the summary, one screen per finding with Now and Suggested wording and phone mockups, tap to choose, and a final table with a line to paste into the chat.

| Field | What to write |
|---|---|
| `summary` | `headline`, `sub`, `top` (up to three fixes) and `good` (what works) |
| `screens` | One per wallet screen: `title`, `theme` (hex colours `bg`, `text`, `header`, `headerText`, `label`, `muted`, `button`, `buttonText`, read from the screenshot) and `blocks` in screen order |
| `blocks` | Each has a unique `id` and a `type`: `field` (`label`, `value`), `note` or `hint` (`text`), or `button` (`text`) |
| `findings` | `title`, `screen` (index), `ids` (blocks that change), `now` (exact words), `suggested`, `changes` (new values by block id), `why`, `source` (`label`, optional Bitcoin Design Guide `url`) and `pending` (the question to confirm, or empty) |

If you only have text and no screenshot, leave `screens` empty and say why in the finding.

Some previews show a still page that does not run scripts, so tell the builder: "If the buttons do not appear, open the file in your browser." Say: "Refresh your Twibbit tab, then tap Home → Copy → Open. No tab open? Double click `twibbit-home.html`." Open it for them only if they ask and your tool can show a local HTML file. If it cannot, or you are not sure it worked, give the file link and say how to open it.

Then update Home, stop and wait for the builder to choose. Do not write to `TWIBBIT.md` yet. When they paste the choices line or tell you their picks, add the chosen wording to `TWIBBIT.md`, marking anything unconfirmed as described in "Carry decisions forward", under a `## Copy` heading, such as the names to use for key things. This also applies if they say to use all suggestions. A line with a [bracket] or a `pending` question is not agreed wording: mark it "(pending)" and list its question under `## To confirm`. Do not overwrite other answers.

When you share the page, finish with: "Pick the words you want, then paste the line into the chat." After you save their choices, ask: "Want me to review the whole screen next, or check more copy?"

## Keep Home up to date

`twibbit-home.html` is where the builder moves between skills. Every page has a Home button that opens it. Update Home before you send your message, every time you write your page, save the builder's choices or get an answer to an open question.
- If it does not exist, copy [`../interview/home-template.html`](../interview/home-template.html) to `twibbit-home.html` in the project root and fill all four tiles from `TWIBBIT.md`.
- Replace only the JSON in its `data` block. Keep the other tiles as they are.
- For your skill set `page` to the file you wrote, and set `status` to the first that fits:
  - `open`: your page is ready but the builder still has to choose something. This applies until you have saved their wording choices.
  - `confirm`: any line under `## To confirm` starts with your skill's name.
  - `done`: neither of the above.
- Only one tile may be `recommended`. If no tile is `open`, give it to the next `new` tile. Otherwise give it to none.
- Copy the lines under `## To confirm` into `confirm`.

## Sources

- The copy first approach, the non native English speaker lens and the privacy lens come from the [VibeDesignSkillBitcoin](https://github.com/mouxdesign/VibeDesignSkillBitcoin) skill.
- The principles are the Twibbit 10 principles listed in the [ux-review skill](../ux-review/SKILL.md).
- [Bitcoin Design Guide](https://bitcoin.design/guide/).
