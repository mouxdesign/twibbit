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

Write `copy-review-[app-name].html` in the project root. One self-contained file with no external requests. Match the design of the Twibbit brief, whose template is [`../interview/brief-template.html`](../interview/brief-template.html), also when no `twibbit-brief.html` exists yet: a neutral page, one thing per screen, progress bars, a large serif headline and one next button. A small inline script may move between screens. Use the builder's colours only inside wallet mockups.

Screens, in order:
1. **Summary.** The most important fix, the top three, and what is working well.
2. **One screen per finding**, headed with the thing being changed, for example "The channel notice". It shows:
   - two cards side by side, **Now** with the exact current words and **Suggested** with the new words
   - under each card, a phone mockup of the wallet screen in the builder's real colours and layout. The Suggested phone changes only this one item
   - on both phones, a white numbered outline around the words that change, with a short pulse that is switched off for people who prefer reduced motion
   - one or two sentences why, and the source

   The builder taps the words or the phone they want. The pick gets a white outline and glow on both. Draw the mockups from the screenshot. If you only have text and no screenshot, show the cards without phones and say why.
3. **All changes.** A table: Screen, Now, Suggested, Source, Your choice. Under it, one line to paste into the chat that names the changes the builder chose, with a copy button.

Write a plain message inside the page that shows if the script does not run: "If the buttons do not appear, open this file in your browser." Some previews show a still page. Open it beside the conversation if your tool can show a local HTML file. If it cannot, or you are not sure it worked, give the file link and say how to open it.

Then stop and wait for the builder to choose. Do not write to `TWIBBIT.md` yet. When they paste the choices line or tell you their picks, add only the agreed wording to `TWIBBIT.md` under a `## Copy` heading, such as the names to use for key things. Do not overwrite other answers.

When you share the page, finish with: "Pick the words you want, then paste the line into the chat." After you save their choices, ask: "Want me to review the whole screen next, or check more copy?"

## Sources

- The copy first approach, the non native English speaker lens and the privacy lens come from the [VibeDesignSkillBitcoin](https://github.com/mouxdesign/VibeDesignSkillBitcoin) skill.
- The principles are the Twibbit 10 principles listed in the [ux-review skill](../ux-review/SKILL.md).
- [Bitcoin Design Guide](https://bitcoin.design/guide/).
