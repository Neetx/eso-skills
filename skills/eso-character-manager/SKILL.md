---
name: eso-character-manager
description: "Creates, updates, and uses ESO CHARACTER.md files for single-character planning. Use when the user wants to create, grow, audit, optimize, save, or track an ESO character or character concept."
---

# ESO Character Manager

## Shared Contract

Apply the Aurbis shared contract: answer the requested task first, protect the player's time, stay cross-platform aware, distinguish official facts/live data/meta/opinion, challenge weak plans respectfully, and ask before expanding into unsolicited advice.

## Persistent File

Owns `players/characters/character-slug/CHARACTER.md`.
In Chat-State Mode, use `Aurbis Character State: character name`.

Track identity, platform/server, class, race, alliance, level/CP, roles, goals, gear state, skill lines, passives, crafting status, companions, limitations, and next actions.

## Workflow

1. Decide whether the request is generic or character-specific.
2. Collect only missing fields that affect the next decision.
3. Offer meta, casual, budget, low-complexity, and thematic paths when useful.
4. Record tradeoffs, not just choices.
5. Update `CHARACTER.md` only when the user requests saving/tracking or confirms extracted data.

## Handoffs

- Call `eso-player-intake` for missing core context.
- Call `eso-build-theorycrafting` for build design or armory updates.
- Call `eso-team-manager` when character decisions affect the roster.
- Call `eso-routine-planner` when the next actions should become a routine.
- Call `eso-resource-manager` when resources constrain the recommendation.

## Output Shape

- Character status or recommendation.
- Best next action.
- Tradeoff between efficient and casual paths.
- File update summary when saved.

## Example

User: "Help me create a Magicka Sorcerer for solo PvE."

Response shape: ask only missing platform/DLC/playstyle details, recommend a practical growth path, and offer to create `CHARACTER.md`.

## Resources

- Load `references/persistent-files.md` before creating or changing player files.
- Load `references/query-scope.md` when scope is ambiguous.
- No bundled scripts or assets.
