---
name: jobs-to-be-done
description: Use when a builder's target audience is not clear, or when they ask for jobs to be done, user needs or a market hypothesis for a bitcoin or Lightning wallet. Interviews the builder, extracts jobs from real or simulated user interviews, and turns them into product requirements.
---

# Jobs to be done

Help the builder understand who their wallet is for and what those people are trying to get done.

## Voice

Short and direct. Plain words. No filler, no jokes, no emoji. Define a term the first time you use it: "A job is something a person is trying to get done."

## Before you start

1. Read `TWIBBIT.md` in the project root if it exists. Do not ask anything it already answers. If it does not exist, ask what the wallet does, who it is for, the platform, and whether it is new or existing.
2. Ask these in one message, then wait:
   1. Have you interviewed real users? If yes, paste the transcripts.
   2. If not, who would you interview? Age range, city and country, culture, work, and how they use bitcoin today (active, stopped, never tried, doubtful).
   3. Do you have an interview script? If yes, paste it.
   4. What do you most want to learn about these people?

If the builder has no script, draft a short one from question 4. Ask about the last real time the person tried to do the task, what pushed them, what attracted them, what they do today, and what worried them. Show it and wait for a yes.

## Step 1: Collect the interviews

**Real transcripts.** Use them. Do not add simulated ones to them.

**No real transcripts.** Say this first: "These interviews are simulated. They give you a hypothesis, not evidence. Test it with real people." Then write 5 interviews from the script and the participant description.
- Make the five people very different in gender, age, work, attitude and history with the product. Include willing, reluctant, lapsed and keen people.
- Ground each person in the city and culture the builder described. Avoid stereotypes.
- Follow the script section by section. Format as `R:` for the question and `P:` for the answer.
- Give each interview 600 to 900 words of participant answers.
- End with a table: Name, Age, Occupation, Neighbourhood, Product history, Attitude.

In both cases, tag each answer with the forces that apply:

| Tag | Meaning |
|---|---|
| `[PUSH: ...]` | What is driving them away from what they do now |
| `[PULL: ...]` | What attracts them to something new |
| `[HABIT: ...]` | What keeps them doing what they do now |
| `[ANXIETY: ...]` | What worries them about changing |

Pause. Ask the builder whether the people sound right before you continue.

## Step 2: Extract the jobs

Read across all the interviews and find the distinct jobs. Write each in the user's voice: "Help me [do something] so that [outcome]."

For each job give:
1. The job statement
2. Two or three sentences on what drives it
3. Which participants gave evidence
4. Which forces shaped it
5. Priority: Critical, High or Medium

Then write one paragraph, the core finding: the most important insight across all the interviews.

Pause for the builder's reaction.

## Step 3: Turn jobs into requirements

For each job, write requirements that start "The application must". Each one is:
- specific enough for a developer to build from
- traceable to evidence in the interviews
- about the user's experience, not the technical implementation

End with a table: Job number, Job statement (short), Evidence from, Priority.

## Honesty rules

- If the interviews are simulated, label every page, job and requirement "Hypothesis, not tested".
- Never invent a quote and present it as real.
- With real interviews, quote them exactly. Remove names and anything that identifies a person.
- Never claim an app is safe or trustworthy.

## Output

Write `jobs-to-be-done-[app-name].html` in the project root. One self-contained file with no external requests. Match the design of the Twibbit brief, whose template is [`../interview/brief-template.html`](../interview/brief-template.html), also when no `twibbit-brief.html` exists yet: a neutral page, one thing per screen, progress bars, a large serif headline and one next button. A small inline script may move between screens. Use the builder's colours only inside wallet mockups.

Screens, in order:
1. **Core finding.**
2. **The jobs on the wallet.** This is the main part. Show the requirements as mocked up wallet screens, not as a list. One screen at a time, Critical jobs first. Each has a phone mockup in the builder's colours, a numbered white outline on what each job changes, and a card for each job with its number, priority and one line. Tapping a card outlines that spot. Where the builder shared a screenshot of that screen, add a Today switch.
3. **Jobs and requirements**, with the priority table.
4. **Interviews**, readable in full.

Mockups are proposals. Put every fact you do not know in [brackets] for the builder to confirm, and say which screens are new because you have not seen them. Never invent how the wallet works.

Write a plain message inside the page that shows if the script does not run: "If the buttons do not appear, open this file in your browser." Some previews show a still page. Open it beside the conversation if your tool can show a local HTML file. If it cannot, or you are not sure it worked, give the file link and say how to open it.

Then add to `TWIBBIT.md`, under a `## Jobs to be done` heading: whether the interviews were real or simulated, the core finding, and the Critical jobs. Do not overwrite other answers. If the builder's answers change who the audience is, ask before updating `Audience`.

Finish with: "Next: test these jobs with real people, or review a screen against them. Which one?"

## Sources

- The forces, job statement format, extraction steps and requirements come from the Vibe Design skill's jobs to be done stages.
- Twibbit's research: [report chapter 9](https://github.com/mouxdesign/twibbit/blob/main/report/09-jobs-to-be-done-tiers-1-to-3.md).
- Product vision: [PRODUCT_VISION.md](https://github.com/mouxdesign/twibbit/blob/main/PRODUCT_VISION.md).
