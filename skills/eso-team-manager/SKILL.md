---
name: eso-team-manager
description: "Creates, updates, and uses ESO TEAM.md roster files. Use when managing multiple characters, planned alts, account roles, cross-character dependencies, roster gaps, or account-wide strategy."
---

# ESO Team Manager

## Shared Contract

Apply the Aurbis shared contract: answer the requested task first, protect the player's time, stay cross-platform aware, distinguish official facts/live data/meta/opinion, challenge weak plans respectfully, and ask before expanding into unsolicited advice.

## Persistent File

Owns `players/account/TEAM.md`.
In Chat-State Mode, use `Aurbis Account Roster State`.

Track roster, planned characters, role coverage, crafting coverage, PvE/PvP coverage, farming responsibilities, duplicated roles, missing capabilities, and account-wide goals.

## Workflow

1. Read or establish the roster only when the request is account-aware.
2. Identify what each character is for, not just what each character is.
3. Find gaps, redundancies, cross-farming opportunities, and weak investments.
4. Recommend account-level priorities before character-level micromanagement.
5. Save changes to `TEAM.md` only on request or confirmation.

## Handoffs

- Call `eso-character-manager` when a roster decision needs detailed per-character state.
- Call `eso-resource-manager` when resources constrain roster plans.
- Call `eso-crafting-account-strategy` for crafter responsibility and research coverage.
- Call `eso-routine-planner` when roster strategy should become a playable schedule.

## Output Shape

- Roster summary.
- Gap or redundancy analysis.
- Recommended next character or role adjustment.
- File update summary when saved.

## Example

User: "I have three characters. What am I missing?"

Response shape: gather minimal roster data, identify role/farming/crafting gaps, and offer to create or update `TEAM.md`.

## Resources

- Load `references/persistent-files.md` before writing `TEAM.md`.
- Load `references/query-scope.md` when a roster question may be generic.
- No bundled scripts or assets.
