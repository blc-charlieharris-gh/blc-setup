# Client updates by build stage: audit and plan (16 Nov)

## What you asked for
1. **No Crew builds at all** (for example retainer only): what they send is a task, as today. On it you reply, tell sales, make a task if needed, then Resolve.
2. **Builds exist but none researched yet:** no task. One Actions card per client ("Not researched yet: this will be picked up at research"), with Resolve.
3. **A build is past research:** it goes on that build's task, as today.

## Audit: does each build have a research step that reads everything?

| Build | Research step? | How we know it's done | Reads onboarding | Photos | Answers | Emails added by hand | Change requests | Brand |
|---|---|---|---|---|---|---|---|---|
| Website | Yes (step 3, research brief) | research saved on the job | Yes | Yes (count; the files go in the build kit) | Yes | Yes | Yes | Yes |
| Google | Yes (Read their profile + Write the plan) | plan written | Yes | Names and counts | Yes | Yes | Yes | Yes |
| Social | Yes (Read their page + AI suggestions) | plan written | Yes | Names and counts | Yes | Yes | Yes | Yes |
| Logo | **No** | nothing | Name and colours only | No | **No** | **No** | Yes | Colours |
| Campaign set-up | **No** | nothing | **No** | **No** | **No** | **No** | **No** | **No** |

What this tells us:
- **Website, Google and Social are ready.** Their research really does pick up everything collected so far, so your rule 2 is safe for them. Pressing research or the plan again later re-reads everything too.
- **Logo has no research step.** Its list starts with "Brief from onboarding", but that's a hand tick, and the logo prompt doesn't read their answers, emails or photos.
- **Campaign set-up has no research step** and reads nothing from the client automatically. Its list goes straight to "Meta access granted".
- "Need help?" messages from their page never go into updates. They make their own task, and that stays.

## Gaps to fix first
1. **Logo:** turn "Brief from onboarding" into a real brief step that reads the same client facts Google and Social read (answers, emails, photos, change requests, colours), and record when it's done. Then a logo job counts as researched once its brief is done.
2. **Campaign:** either count a campaign as "in motion" as soon as its set-up task exists (updates go straight to the task), or add a research step to it. Recommended: count it in motion, because nothing on the campaign reads client info by itself, so someone has to look.

## The build, once those are agreed
1. **One stage check per client** (SQL): no builds / builds waiting for research / a build in motion.
2. **The update arrives** (`hub_client_update_add`):
   - in motion: on the build task, as today
   - waiting for research: no task, one Actions card per client
   - no builds: its own task, as today
3. **When research runs while an update is waiting:** the update resolves itself with "Picked up by research", and the card clears.
4. **Updates tab:** waiting lines say "Waiting for research" instead of "Needs resolving".
5. **Tests, What's new, test-list checks.**

## Decided (Charlotte, 16 Nov)
1. **Campaign:** in motion as soon as its set-up task exists.
2. **Logo:** "Brief from onboarding" becomes a real brief step that reads everything new before logos are made. A logo job counts as researched once its brief is done.
3. **Before research:** the Actions card is enough. If something needs work, make a task from the update.
4. **Builds begun early** (Begin now) work by the same rule: each build counts as soon as its own research is done, whatever stage onboarding is at.

## More gaps found (16 Nov, to settle in the build)
1. **All builds finished:** a client whose builds are all Done (a live retainer client after launch, for example) counts as **no builds**. They get a task of their own, as today, and each finished build still offers "Add a task" or "Not needed" on the update.
2. **One build researched, another not:** the update goes on the researched build's task. In "Add to crew builds", the build that hasn't started shows no box. Instead, in plain words: "No need to send this to the Google audit: that job hasn't started yet. When we do its research, everything they've sent, including this, goes into it automatically."
3. **Former clients:** rare. If someone who has left sends something, it makes one Actions card ("A former client sent something"). No task.
4. **Owner:** checked. Every update task has an owner today (the client owner, else Parameters > Who does what), so nothing goes unowned.

## Where something sent before research goes
- It joins their client update and shows on their **Updates** tab, marked "Waiting for research".
- One **Actions** card per client says it will be picked up at research. From there you can open the update to read it, make a task if it needs one, or Resolve it.
- When a build's research runs, a waiting update resolves itself ("Picked up by research") and the card clears.
