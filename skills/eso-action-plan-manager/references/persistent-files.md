# Persistent Player Files

Use this reference when creating or updating player-state data.

## Storage Modes

- `Workspace Mode` is the default when the host provides a writable workspace. Create or update the Markdown files at the paths below.
- `Chat-State Mode` is the fallback when no writable workspace exists. Keep the data in the chat as named state blocks; do not offer downloads, attachments, or fake saved files.
- In both modes, the Markdown structure remains the canonical data format.

## Location

Persistent player files live outside `skills/`:

- `players/account/TEAM.md`
- `players/account/RESOURCES.md`
- `players/account/ROUTINE.md`
- `players/account/GUILD.md`
- `players/account/CREATORS.md`
- `players/account/RESEARCH.md`
- `players/characters/character-slug/CHARACTER.md`
- `players/characters/character-slug/BUILDS.md`
- `players/characters/character-slug/ACTION_PLAN.md`

## Chat-State Names

Use readable names instead of raw paths when working in Chat-State Mode:

| Workspace file | Chat-State name |
|---|---|
| `players/account/TEAM.md` | `Aurbis Account Roster State` |
| `players/account/RESOURCES.md` | `Aurbis Account Resources State` |
| `players/account/ROUTINE.md` | `Aurbis Routine State` |
| `players/account/GUILD.md` | `Aurbis Guild State` |
| `players/account/CREATORS.md` | `Aurbis Creator References State` |
| `players/account/RESEARCH.md` | `Aurbis Crafting Research State` |
| `players/characters/character-slug/CHARACTER.md` | `Aurbis Character State: character name` |
| `players/characters/character-slug/BUILDS.md` | `Aurbis Build Armory State: character name` |
| `players/characters/character-slug/ACTION_PLAN.md` | `Aurbis Character Action Plan State: character name` |

## File Ownership

- `eso-character-manager` owns `CHARACTER.md`.
- `eso-team-manager` owns `TEAM.md`.
- `eso-build-theorycrafting` owns `BUILDS.md`.
- `eso-action-plan-manager` owns `ACTION_PLAN.md`.
- `eso-resource-manager` owns `RESOURCES.md`.
- `eso-routine-planner` owns `ROUTINE.md`.
- `eso-guild-social-manager` owns `GUILD.md`.
- `eso-content-creator-social-manager` owns `CREATORS.md`.
- `eso-crafting-research-planner` owns `RESEARCH.md`.

## Update Discipline

- Ask before creating or changing persistent files unless the user explicitly requested tracking, saving, updating, or planning.
- Preserve uncertain extracted values as `needs confirmation` instead of treating them as facts.
- Include `Last updated` and, when relevant, source date or patch/update context.
- In Chat-State Mode, say that the state was updated in the current chat, not saved to a workspace.
