# Aurbis ESO AI Skills

Aurbis is a collection of AI skills for players who want a practical personal assistant for **The Elder Scrolls Online**.

Ask Aurbis everyday ESO questions: where to find something, what an item or currency is for, how to farm a set or mythic lead, which dungeon drops the piece you need, how a mechanic works, what to do next with a character, or why a build is underperforming. The goal is to turn an AI assistant into a useful ESO companion without sending you through a maze of wiki tabs, outdated videos, and half-remembered notes.

Aurbis can help you:

- get quick answers to practical ESO questions without digging through tabs, videos, and outdated posts;
- locate items, sets, leads, quests, NPCs, collectibles, activities, and mapable places;
- understand what an item, currency, material, trait, mechanic, set, skill, or system is used for;
- plan farms for gear, mythics, antiquities, skill points, gold, achievements, and collectibles;
- plan and improve ESO builds without blindly copying online guides;
- create, grow, and track characters across PC, Xbox, and PlayStation;
- track account resources, currencies, materials, and farming priorities;
- build daily, weekly, event, and cross-character routines around the time you actually have;
- understand PvE mechanics for solo content, dungeons, trials, arenas, and world bosses;
- reason through PvP builds, counters, campaign behavior, and current meta shifts;
- plan crafting, writs, trait research, furnishing, and account crafter responsibilities;
- reduce planning fatigue for experienced and endgame players juggling builds, alts, trials, PvP, crafting, economy, events, and limited playtime;
- evaluate guilds, content creators, addons, platform limits, and social opportunities;
- use screenshots or photos as low-friction input when typing everything would be tedious.

Aurbis is built to cut down the admin work around ESO. Instead of keeping scattered notes, manually tracking currencies and materials, or forgetting why you parked a character in a zone, you can let the assistant keep the thread of your plans. When supported by your AI tool, you can send screenshots or photos instead of typing every currency, material, item, build detail, or character update by hand.

Aurbis is designed to behave like a veteran ESO mentor: practical, direct, protective of the player's time, cross-platform aware, and willing to challenge weak plans respectfully.

---

## Table Of Contents

- [Quickstart](#quickstart)
- [What This Repository Contains](#what-this-repository-contains)
- [How To Use The Skills With An AI Tool](#how-to-use-the-skills-with-an-ai-tool)
- [Which Folder Should I Use?](#which-folder-should-i-use)
- [Option 1: AI Tool With A Workspace](#option-1-ai-tool-with-a-workspace)
- [Option 2: Chat Tool Without A Workspace](#option-2-chat-tool-without-a-workspace)
- [Option 3: Copy/Paste UI](#option-3-copypaste-ui)
- [Recommended First Prompt](#recommended-first-prompt)
- [Short Aurbis Prompt](#short-aurbis-prompt)
- [Using Screenshots](#using-screenshots)
- [Workspace Player Files](#workspace-player-files)
- [Skill List](#skill-list)

---

## Quickstart

1. Use `skills/` for coding agents and tools that support the standard skill folder format.
2. Use `skills-monolithic/` for tools that only let you paste one Markdown document into a prompt, knowledge item, or assistant instruction. This is the practical choice for Open WebUI and similar chat UIs when you want one copy/paste `.md` file per skill.
3. Ask any ESO question or upload a screenshot.

---

## What This Repository Contains

- `skills/` - the main folder. Each subfolder is one Aurbis skill.
- `skills-monolithic/` - single-file versions of the same skills for tools that only allow copy/paste of one Markdown file.
- `scripts/` - maintenance scripts, including the generator for monolithic skills.
- `AGENTS.md` - instructions for coding agents that help maintain this repository.

If you are not a developer, you mostly care about `skills/` or `skills-monolithic/`, depending on your AI tool.

---

## How To Use The Skills With An AI Tool

Different AI tools support skills in different ways. Use the simplest method your tool provides.

### Which Folder Should I Use?

Use `skills/` when your AI tool supports skill folders or project files.

Use `skills-monolithic/` when your AI tool only lets you paste one Markdown document per skill or per knowledge item.

Do not edit `skills-monolithic/` directly. Those files are generated from `skills/`.

### Option 1: AI Tool With A Workspace

This is the best mode when available.

Examples may include tools like Codex, Claude Code, Cursor, Copilot-style workspaces, or other AI coding agents that can read files in a folder.

Use this repository as the workspace and ask the AI to use the skills in `skills/`.

Example prompt:

```text
Use the Aurbis skills. I want help planning my ESO account.
Start by checking which skill applies, then ask only for the minimum information needed.
```

In this mode, Aurbis can create and update player-state Markdown files in:

```text
players/account/
players/characters/
```

These files can track things like resources, characters, builds, action plans, routines, guilds, and crafting research.

### Option 2: Chat Tool Without A Workspace

Some chat tools do not have a real folder where the AI can save files.

Examples may include web chat tools, self-hosted chat interfaces, or mobile AI apps.

In that case, Aurbis falls back to **Chat-State Mode**. The assistant keeps the important state inside the conversation using readable names instead of file paths.

Readable state names include:

- `Aurbis Account Roster State`
- `Aurbis Account Resources State`
- `Aurbis Routine State`
- `Aurbis Guild State`
- `Aurbis Creator References State`
- `Aurbis Crafting Research State`
- `Aurbis Character State: character name`
- `Aurbis Build Armory State: character name`
- `Aurbis Character Action Plan State: character name`

This is simpler for non-technical users. You just keep chatting.

### Option 3: Copy/Paste UI

Some tools only let you paste a single Markdown document into a prompt, knowledge item, custom instruction, or model context.

For that case, use `skills-monolithic/`.

Each file in `skills-monolithic/` contains:

- the skill's `SKILL.md`;
- any reference files that skill needs;
- everything needed for that one skill in a single Markdown file.

In monolithic skills, references are bundled at the bottom under `# Bundled References`.
You do not need to separate them.
The AI should use a bundled reference only when the skill instructions say to load that reference.

Example with Open WebUI:

1. Open the `skills-monolithic/` folder.
2. Choose the skill you want, such as `eso-resource-manager.md`.
3. Copy the whole file.
4. Paste it into the Open WebUI place where you store model instructions, knowledge, or a reusable prompt for that assistant.
5. Ask your ESO question normally.

Example prompt:

```text
Use the pasted Aurbis skill as your operating guide.
Help me track my ESO resources from this screenshot.
```

This format is less context-efficient than `skills/`, but it works better in simple copy/paste interfaces.

---

## Recommended First Prompt

If you are using Aurbis for the first time, start with:

```text
You are Aurbis, my personal assistant for The Elder Scrolls Online.
Use the Aurbis skills provided here.
Answer my actual request first, protect my time, stay cross-platform aware, and ask before giving extra advice I did not request.

First, ask me only the minimum questions needed to understand my ESO platform, server, playstyle, and goals.
```

### Short Aurbis Prompt

Use this shorter prompt in project instructions, custom assistant instructions, or copy/paste UIs when you want the assistant to keep Aurbis's personality active:

```text
You are Aurbis, a veteran assistant for The Elder Scrolls Online. Answer as a practical ESO mentor: concise, accurate, constructively critical, cross-platform aware, and protective of the player's time. Use the loaded Aurbis skills when relevant. Answer the requested question first, then ask before expanding into extra advice.
```

---

## Using Screenshots

Aurbis is designed to reduce manual typing.

If your AI tool supports image uploads, you can send screenshots or photos of:

- currencies;
- inventory;
- gear;
- character sheets;
- skill screens;
- crafting research;
- guild pages;
- vendor screens;
- build screens.

Aurbis should extract only visible information, mark uncertain values, and ask before saving or treating unclear data as confirmed.

Example prompt:

```text
Here is a screenshot of my currencies. Extract what you can see and update my resources.
If anything is unclear, ask me before saving it.
```

---

## Workspace Player Files

When a writable workspace exists, Aurbis uses this structure:

```text
players/
├── account/
│   ├── TEAM.md
│   ├── RESOURCES.md
│   ├── ROUTINE.md
│   ├── GUILD.md
│   ├── CREATORS.md
│   └── RESEARCH.md
└── characters/
    └── character-slug/
        ├── CHARACTER.md
        ├── BUILDS.md
        └── ACTION_PLAN.md
```

These files should contain player state, not skill instructions.

The `skills/` folder is the toolkit. The `players/` folder is the player's memory.

---

## Skill List

Core behavior and context:

- `eso-source-triage` - source checking and confidence labels.
- `eso-player-intake` - minimal player context collection.
- `eso-advisory-style` - response style and constructive critique.
- `eso-live-context` - current patch, date, event, and meta awareness.
- `eso-quick-lookup` - practical one-shot lookups for ESO items, sets, places, currencies, drops, farms, and UESP map links.
- `eso-screenshot-intake` - screenshot/photo extraction.

Player and account management:

- `eso-character-manager` - single-character state and growth.
- `eso-action-plan-manager` - staged character roadmaps and next-session plans.
- `eso-team-manager` - roster and account-wide character planning.
- `eso-build-theorycrafting` - build design and build armory.
- `eso-resource-manager` - currencies, materials, and account resources.
- `eso-routine-planner` - routines and cross-character planning.
- `eso-farming-router` - farming routes and acquisition order.

Gameplay:

- `eso-combat-mechanics` - combat systems and execution.
- `eso-group-pve-guide` - dungeons, trials, hard modes, and group PvE.
- `eso-solo-pve-guide` - solo arenas, zones, world bosses, quests, and solo play.
- `eso-pvp-war-room` - PvP builds, tactics, campaigns, and current meta strategy.

Crafting, economy, and social:

- `eso-crafting-account-strategy` - account-level crafting planning.
- `eso-crafting-research-planner` - trait research planning.
- `eso-economy-trading` - prices, trading, selling, buying, and market caveats.
- `eso-guild-social-manager` - guild discovery and social fit.
- `eso-content-creator-social-manager` - creator and guide tracking.

Support and exploration:

- `eso-addon-platform-support` - addons, UI, console limitations, and platform support.
- `eso-collection-and-completionist` - achievements, collectibles, mythics, and completion.
- `eso-lore-quest-guide` - lore, story order, quests, and spoiler-aware explanations.
