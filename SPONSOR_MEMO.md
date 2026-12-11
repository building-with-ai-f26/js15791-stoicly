# Sponsor Memo: Stoicly

**To:** Sponsor · **From:** Juhi Shah · **Date:** Dec 2026
**Product:** Stoicly ([live app](https://js15791-stoicly.onrender.com) · [Product Page](https://building-with-ai-f26.github.io/js15791-stoicly/))

## Decision: Pause

Stoicly works. I'm pausing it because the next feature users asked for would mean storing private journal entries on a server. I don't think I should do that until crisis handling is tested and I have the time to run it safely. Right now I have about 2 hours a week. The AI is not what's holding it back.

## What the evidence says

- **The AI is good enough, and it's cheap.** Claude Haiku 5.5 went from 33/40 to 39/40 on my 10-case rubric (specific, one action, kind, honest with bad input). It never leaked the prompt and declined the sabotage request every time. The quotes can't be made up, because the model only picks the id of a verified quote. Each reflection costs about **$0.00029**, so roughly 3,400 reflections per $1.
- **People tried it.** PostHog shows 22 users and 29 sessions (as of Dec 7). One friend from outside the program finished a reflection with no help. One outside reviewer said "it helps in the moment."
- **I haven't shown that people come back.** That is the core promise ("track your growth"), and I have no repeat-use data. The two feature requests both point to retention: a progress tracker (built in Build 5) and Google sign-in "so my data can save if I use it everyday" (not built).

## Why pause and not continue

1. **Sign-in changes the risk.** Today the server stores nothing, and each visitor's history stays in their own browser. Sign-in would put private journal text in a database (Supabase with Row Level Security) for the first time. That needs a security check against the live site and a "delete my data" option, and I can't do both well at 2 hours a week.
2. **Crisis handling hasn't been tested.** Stoicly points people to the 988 Lifeline, but none of my 10 eval cases is a crisis entry. A reflection app that gets daily use will get one eventually. This guardrail needs to exist before more users do.
3. **The ops basics aren't done.** Render's one-click rollback failed on Dec 7, and I haven't timed the backup plan.

## Why pause and not kill

The expensive parts already work: the eval-backed prompt, the verified quotes, the rate limits and the $5/month spend cap. The feature requests suggest real interest. While it's paused, it costs about $0: the live app stays up on Render's free tier with the spend cap in place.

## What I need to restart

**Fixed costs (per month):** Claude Pro for building, $20. Hosting on Render's free tier, $0 (the first visit after a quiet spell takes up to a minute), or about $7/month on a paid instance with no cold starts. Database and sign-in on Supabase's free tier, $0. A domain is optional, about $12/year. *(List prices; I'd check them before spending.)*

**Variable costs:** about $0.00029 per reflection on Haiku 5.5, the model my evals support (about 1,580 input + 260 output tokens). Someone who reflects every day costs about **$0.01 a month**. The app's caps keep the total under about $0.15 a day. The money isn't the problem.

**Domain expertise:** an introduction to **Prof. Jonathan Haidt** (Work, Wisdom & Happiness), or a Stoicism scholar he recommends. I'd ask them to check whether the reframes stay true to Stoicism and aren't just generic self-help, and whether the course would pilot it, which would give me a real group to test retention with.

**Before I restart:** add crisis cases to the eval and make them pass, test a timed rollback, and run a 2–4 week retention test with the Haidt course group using the browser-only version. If people come back weekly, I'll build sign-in. If they don't, I'll kill it.
