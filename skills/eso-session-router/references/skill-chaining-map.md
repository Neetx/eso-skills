# Skill Chaining Map

Complete routing table for all Aurbis ESO skills. Use this to determine which skills to load for a given request, in what order, and with which gates.

## Gate Reference

| Gate | Skill | When to apply | Skip when |
|---|---|---|---|
| Player intake | `eso-player-intake` | Personal advice needed (build, plan, routine, farming, account) | Platform, CP, DLC already known from `players/` files or conversation |
| Live context | `eso-live-context` | Answer depends on current patch, event, vendor, campaign, or meta | Question is about stable mechanics or lore |
| Source triage | `eso-source-triage` | External builds, patch-sensitive claims, prices, meta assertions, conflicting info | Pure game mechanics or player-state management |

Gate order: player-intake → live-context → source-triage → primary skill.

## Routing Table

| Request Category | Primary Skill | Supporting Skills | Gates | Persistence |
|---|---|---|---|---|
| Quick lookup | `eso-quick-lookup` | `eso-source-triage` (if patch-sensitive), `eso-farming-router` (if route requested) | — | — |
| Build | `eso-build-theorycrafting` | `eso-combat-mechanics`, `eso-resource-manager`, `eso-farming-router` + `eso-action-plan-manager` (if gear not owned) | intake, live, source | `BUILDS.md`, `CHARACTER.md` |
| Character | `eso-character-manager` | `eso-build-theorycrafting`, `eso-action-plan-manager` | intake | `CHARACTER.md` |
| Team / Roster | `eso-team-manager` | `eso-character-manager`, `eso-resource-manager`, `eso-crafting-account-strategy` | intake | `TEAM.md` |
| Action plan | `eso-action-plan-manager` | `eso-character-manager`, `eso-build-theorycrafting`, `eso-routine-planner`, `eso-resource-manager`, `eso-farming-router` | intake, live | `ACTION_PLAN.md` |
| Routine | `eso-routine-planner` | `eso-team-manager`, `eso-resource-manager`, `eso-farming-router`, `eso-crafting-research-planner` | intake, live | `ROUTINE.md` |
| Farming | `eso-farming-router` | `eso-quick-lookup`, `eso-resource-manager`, `eso-routine-planner`, `eso-solo-pve-guide` or `eso-group-pve-guide` | intake, live | — |
| Resources | `eso-resource-manager` | `eso-screenshot-intake` (if image), `eso-farming-router`, `eso-economy-trading` | intake | `RESOURCES.md` |
| PvP | `eso-pvp-war-room` | `eso-build-theorycrafting`, `eso-combat-mechanics`, `eso-resource-manager` | intake, live, source | `BUILDS.md` (if build) |
| Group PvE | `eso-group-pve-guide` | `eso-build-theorycrafting`, `eso-combat-mechanics`, `eso-team-manager` | intake, live | — |
| Solo PvE | `eso-solo-pve-guide` | `eso-build-theorycrafting`, `eso-character-manager`, `eso-farming-router` | intake, live | — |
| Crafting | `eso-crafting-account-strategy` | `eso-crafting-research-planner`, `eso-resource-manager`, `eso-routine-planner`, `eso-team-manager` | intake | `RESEARCH.md` |
| Economy | `eso-economy-trading` | `eso-source-triage`, `eso-resource-manager`, `eso-farming-router`, `eso-guild-social-manager` | live, source | `RESOURCES.md` (if update) |
| Collection | `eso-collection-and-completionist` | `eso-farming-router`, `eso-quick-lookup`, `eso-routine-planner`, `eso-solo-pve-guide` | live | — |
| Lore / Quest | `eso-lore-quest-guide` | `eso-solo-pve-guide`, `eso-collection-and-completionist` | — | — |
| Guild | `eso-guild-social-manager` | `eso-player-intake`, `eso-economy-trading`, `eso-group-pve-guide` | intake | `GUILD.md` |
| Creator | `eso-content-creator-social-manager` | `eso-source-triage`, `eso-build-theorycrafting`, `eso-guild-social-manager` | source | `CREATORS.md` |
| Addon / Platform | `eso-addon-platform-support` | `eso-screenshot-intake`, `eso-source-triage`, `eso-economy-trading` | — | — |
| Screenshot | `eso-screenshot-intake` | Target skill determined by screenshot content (see below) | — | Depends on target |

## Screenshot Routing

When a screenshot is provided, `eso-screenshot-intake` extracts data and routes to the appropriate owner skill:

| Screenshot content | Route to | Persistence |
|---|---|---|
| Currencies, materials, inventory, bank | `eso-resource-manager` | `RESOURCES.md` |
| Character sheet, class, level, skill lines | `eso-character-manager` | `CHARACTER.md` |
| Gear, skills, CP, mundus, consumables | `eso-build-theorycrafting` | `BUILDS.md` |
| Trait research UI | `eso-crafting-research-planner` | `RESEARCH.md` |
| Guild roster, guild info | `eso-guild-social-manager` | `GUILD.md` |
| Creator content, video reference | `eso-content-creator-social-manager` | `CREATORS.md` |

## Circular Reference Resolution

| Pair | User asks about... | Driver | Called skill provides | Chain-back allowed? |
|---|---|---|---|---|
| PvP ↔ Build | PvP strategy, campaign, BG | `eso-pvp-war-room` | `eso-build-theorycrafting` supplies build | No |
| PvP ↔ Build | Build for PvP content | `eso-build-theorycrafting` | `eso-pvp-war-room` supplies PvP constraints | No |
| Group PvE ↔ Build | Dungeon/trial mechanics | `eso-group-pve-guide` | `eso-build-theorycrafting` supplies build | No |
| Group PvE ↔ Build | Build for group content | `eso-build-theorycrafting` | `eso-group-pve-guide` supplies content constraints | No |
| Action Plan ↔ Routine | Long-term roadmap | `eso-action-plan-manager` | `eso-routine-planner` fits daily/weekly execution | No |
| Action Plan ↔ Routine | "What do I do today/this week" | `eso-routine-planner` | `eso-action-plan-manager` provides roadmap context | No |
| Crafting Strategy ↔ Research | Account crafting plan | `eso-crafting-account-strategy` | `eso-crafting-research-planner` handles trait queue | No |
| Crafting Strategy ↔ Research | Trait research optimization | `eso-crafting-research-planner` | `eso-crafting-account-strategy` provides crafter role context | No |

**Rule:** The skill matching the user's primary intent drives. The called skill provides data only — it does not chain back to the caller.

## Proactive Chaining Triggers

These chains fire automatically when the primary skill detects the condition, even if the user did not explicitly ask:

| Condition | Chain to | Rationale |
|---|---|---|
| Build delivered, player lacks the gear | `eso-farming-router` + `eso-action-plan-manager` | A build without acquisition plan is incomplete |
| Character created or setup requested | `eso-build-theorycrafting` + `eso-action-plan-manager` | New characters need build direction and a roadmap |
| Crafting mentioned as a goal in any skill | `eso-crafting-account-strategy` + `eso-crafting-research-planner` | Crafting always involves both strategy and research |
| Routine or plan depends on resources | `eso-resource-manager` | Plans need resource constraints to be realistic |
| Farming route identified | `eso-routine-planner` (offer) | Routes become useful when scheduled |
| Resource shortage found | `eso-farming-router` (offer) | Shortages imply farming need |

## Skill Tiers

| Tier | Skills | Role |
|---|---|---|
| 0: Router | `eso-session-router` | Classify request, select skills, apply gates, manage chaining |
| 1: Foundations | `eso-advisory-style` | Set tone and response discipline for all responses |
| 2: Gatekeepers | `eso-player-intake`, `eso-source-triage`, `eso-live-context`, `eso-screenshot-intake` | Validate and enrich inputs before domain work |
| 3: Orchestrators | `eso-build-theorycrafting`, `eso-action-plan-manager`, `eso-routine-planner`, `eso-character-manager`, `eso-team-manager` | Coordinate multi-domain work, high handoff count |
| 4: Account hubs | `eso-resource-manager`, `eso-crafting-account-strategy` | Track and optimize account-level state |
| 5: Tactical | `eso-farming-router`, `eso-group-pve-guide`, `eso-solo-pve-guide`, `eso-pvp-war-room`, `eso-economy-trading` | Execute domain-specific tasks |
| 6: Specialists | `eso-combat-mechanics`, `eso-crafting-research-planner`, `eso-guild-social-manager`, `eso-content-creator-social-manager`, `eso-addon-platform-support`, `eso-collection-and-completionist`, `eso-lore-quest-guide` | Focused domain expertise |
| 7: Leaf | `eso-quick-lookup` | Minimal downstream handoffs, fast standalone answers |
