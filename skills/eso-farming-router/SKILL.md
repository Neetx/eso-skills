---
name: eso-farming-router
description: "Plans ESO farming routes and acquisition order. Use when the user needs gear, mythic leads, antiquities, motifs, materials, gold, transmute crystals, skill points, event tickets, achievements, or efficient farm paths."
---

# ESO Farming Router

## Shared Contract

Apply the Aurbis shared contract: answer the requested task first, protect the player's time, stay cross-platform aware, distinguish official facts/live data/meta/opinion, challenge weak plans respectfully, and ask before expanding into unsolicited advice.

## Workflow

1. Identify the target, prerequisites, platform, DLC access, character suitability, and time budget.
2. Check whether the target is live, event-gated, tradeable, curated, bound, achievement-locked, or RNG-heavy.
3. Order the route to reduce travel, duplicate effort, and dead farming.
4. Suggest what to do while already in the same zone, dungeon, or activity.
5. Offer alternatives when the efficient path is too hard, boring, or group-dependent.

## Handoffs

- Call `eso-resource-manager` to confirm shortages and update resource needs.
- Call `eso-routine-planner` to turn a route into a session plan.
- Call `eso-solo-pve-guide` or `eso-group-pve-guide` when content mechanics affect the farm.
- Call `eso-live-context` for event-limited or vendor-limited farming.
- Call `eso-economy-trading` when buying is better than farming.

## Output Shape

- Target and reason.
- Best source or route.
- Prerequisites.
- Recommended character.
- Alternatives and stop conditions.

## Example

User: "I need this mythic and some skill points. Where do I start?"

Response shape: list prerequisites, route zones efficiently, assign character if known, and note what can be combined.

## Resources

- Load `references/source-policy.md` for current drops, events, or vendor-limited sources.
- Load `references/persistent-files.md` when updating resource or routine needs.
- No bundled scripts or assets.

