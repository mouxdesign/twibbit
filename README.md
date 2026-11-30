![We asked 10 bitcoin builders how they really build: Bitcoin Design Guide UXR Research Report](report/cover.png)

# Twibbit

An open-source UX agent for bitcoin builders, built in public. You hand it to the AI agent you already use, and it carries a UX designer's judgment about how bitcoin apps should look and behave.

**Website and waitlist:** [twibbit.xyz](https://twibbit.xyz) · **Research report on the site:** [twibbit.xyz/research.html](https://twibbit.xyz/research.html)

## Start in four steps

**1. Install.** Run this in your project folder. You need [Node.js](https://nodejs.org). The command uses the open [skills](https://github.com/vercel-labs/skills) installer. This example installs for Claude Code.

```bash
npx skills add mouxdesign/twibbit --skill '*' --agent claude-code
```

**2. Start.** Open your AI agent in the same folder and type:

```text
Start Twibbit
```

**3. Check your brief.** Answer the questions. Twibbit makes a page, `twibbit-brief.html`. Open it and say what is wrong.

**4. Pick a skill.** When your brief is right, choose what to do next. Home, `twibbit-home.html`, shows where you are. Type any of these in your agent:

| Skill | What you get | Type |
|---|---|---|
| UX review | Fixes for your screens, beside the Twibbit principles and the Bitcoin Design Guide | `Begin UX review` |
| Copy | Clearer words for your screens. You choose | `Use the copy skill` |
| Jobs to be done | What your users are trying to get done | `Use the jobs to be done skill` |
| Branding (optional) | Three new looks beside your current one | `Use the branding skill` |

## The research behind it

*We asked 10 bitcoin builders how they really build.* This is the Bitcoin Design Guide UXR Research Report, a transparent overview of every interview, with no assumptions and just real stories. Research by Mogashni, for the Bitcoin Design Community, supported by Spiral.

**What we found**

- **10 of 10** use AI to help write code.
- **6 of 10** use portable skill or instruction files.
- **6 of 10** make UX decisions without a UX specialist.
- **7 of 10** had AI output that was made up, wrong or misaligned.
- **9 of 10** asked for a skill or an agent their AI can connect to.

## The chapters

1. [Most builders no longer write the code](report/01-most-builders-no-longer-write-the-code.md)
2. [An idea that waited since 2012](report/02-an-idea-that-waited-since-2012.md)
3. [The ground kept moving under them](report/03-the-ground-kept-moving-under-them.md)
4. [Thirty wallets on one phone](report/04-thirty-wallets-on-one-phone.md)
5. [Don't send me a design file](report/05-dont-send-me-a-design-file.md)
6. [Seven in ten saw the AI get it wrong](report/06-seven-in-ten-saw-the-ai-get-it-wrong.md)
7. [Fewer humans in the room](report/07-fewer-humans-in-the-room.md)
8. [Nine in ten want the same thing](report/08-nine-in-ten-want-the-same-thing.md)
9. [Jobs to be done: tiers 1 to 3](report/09-jobs-to-be-done-tiers-1-to-3.md)
10. [Where do we go from here?](report/10-where-do-we-go-from-here.md)
11. [AI-powered UX design](report/11-ai-powered-ux-design.md)
12. [Thank you](report/12-thank-you.md)

Prefer one page? Read the [full report](report/full-report.md).

## Where the project is

- **Done:** stage one, the research interviews.
- **Done:** stage two, processing the interviews into a high-level overview.
- **Done:** stage three, building out a [product vision](PRODUCT_VISION.md) and MVP spec.
- **Done:** stage four, building the MVP.
- **In progress:** getting it out into the ecosystem.
- **To do:** the final stage, iterating on builder feedback.

## What is in this repo

- [`PRODUCT_VISION.md`](PRODUCT_VISION.md) is the Twibbit product vision: who it's for, what it is and how the MVP works.
- `report/` is the research report, one file per chapter plus the [full report](report/full-report.md).
- `skills/` is where the Twibbit agent and its skill files live. Anyone can propose a new skill or an improvement to an existing one.
- [`CONTRIBUTING.md`](CONTRIBUTING.md) explains how to contribute.
- [`LICENSE`](LICENSE) is MIT. Free and open source.
- The [Bitcoin Design Guide](https://bitcoin.design/guide/) screens in `skills/ux-review/guide-screens/` are by the Bitcoin Design Community, licensed [CC BY 4.0](skills/ux-review/guide-screens/LICENSE.md).

## Get involved

- **Use it:** join the waitlist at [twibbit.xyz](https://twibbit.xyz) and hear the day it lands.
- **Contribute:** open an issue or a pull request. See [CONTRIBUTING.md](CONTRIBUTING.md). Ideas for skills, corrections and fixes are all welcome.
- **Follow the thinking:** this work is tracked in public in [Bitcoin Design Guide issue #1221](https://github.com/BitcoinDesign/Guide/issues/1221).

Research by Mogashni, for the Bitcoin Design Community, supported by Spiral.
