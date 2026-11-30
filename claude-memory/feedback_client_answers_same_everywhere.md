---
name: feedback-client-answers-same-everywhere
description: "Any change to a client answer (field, option, new question) goes into the onboarding form, our client card AND their portal in the same change, by default"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 6b2e5da6-ec4f-4bf4-9c30-b359d2fbd957
  modified: 2026-11-25T10:18:55.460Z
---

A client answer lives in three places that must stay in step: the onboarding form (src/components/hub/onboarding, e.g. CriteriaFields), our client card (e.g. Company details > Finance box) and their portal (e.g. FinanceApprovalItem), plus the readers behind them (onboardingAnswerMap, onboardingAnswersView, the client-portal edge fn, launch rules). Charlotte 25 Nov 2026, finance "other offers": "I was hoping you would consider that standard. We can't have drifts. The onboarding can't be different, otherwise we're going to cause divergence in data."

**Why:** an answer added in one place only means clients give it in one route and not another, so the data diverges.

**How to apply:** treat all three as one change without being asked; if the onboarding form has the section switched off (financeDetails={false}), add the question to the live part. Extends [[feedback_whole_impact_before_any_change]].
