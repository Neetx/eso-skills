# Aurbis ESO Skills

Aurbis is a skill kit for building an AI assistant dedicated to **The Elder Scrolls Online**.

The goal is simple: give an AI assistant enough structure to help a player with ESO builds, characters, resources, routines, crafting, PvE, PvP, guilds, content creators, lore, and live-game decisions without turning every question into a wiki search.

Aurbis is designed to behave like a veteran ESO mentor: practical, direct, protective of the player's time, cross-platform aware, and willing to challenge weak plans respectfully.

## What This Repository Contains

- `skills/` - the main folder. Each subfolder is one Aurbis skill.
- `skills-monolithic/` - single-file versions of the same skills for tools that only allow copy/paste of one Markdown file.
- `scripts/` - maintenance scripts, including the generator for monolithic skills.
- `AGENTS.md` - instructions for coding agents that help maintain this repository.

If you are not a developer, you mostly care about `skills/` or `skills-monolithic/`, depending on your AI tool.

## What A Skill Is

A skill is a small instruction package for an AI assistant.

Each skill teaches the assistant how to handle one kind of ESO task. For example:

- `eso-build-theorycrafting` helps design and track builds.
- `eso-resource-manager` helps manage currencies, materials, and account resources.
- `eso-routine-planner` helps plan daily, weekly, or event routines.
- `eso-screenshot-intake` helps extract useful information from screenshots or photos.
- `eso-pvp-war-room` helps with PvP strategy and current-meta reasoning.

Each skill has a `SKILL.md` file. That file tells the AI:

- when to use the skill;
- what information to ask for;
- what sources to trust;
- what other skills may help;
- what kind of answer to produce.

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
Use the Aurbis skills in this workspace. I want help planning my ESO account.
Start by checking which skill applies, then ask only for the minimum information needed.
```

In this mode, Aurbis can create and update player-state Markdown files in:

```text
players/account/
players/characters/
```

These files can track things like resources, characters, builds, routines, guilds, and crafting research.

### Option 2: Chat Tool Without A Workspace

Some chat tools do not have a real folder where the AI can save files.

Examples may include web chat tools, self-hosted chat interfaces, or mobile AI apps.

In that case, use **Chat-State Mode**. The assistant keeps the important state inside the conversation using readable names instead of file paths.

Example prompt:

```text
Use Aurbis Chat-State Mode. Do not create downloadable files.
Keep my ESO account state in the chat using readable state names.
```

Readable state names include:

- `Aurbis Account Roster State`
- `Aurbis Account Resources State`
- `Aurbis Routine State`
- `Aurbis Guild State`
- `Aurbis Creator References State`
- `Aurbis Crafting Research State`
- `Aurbis Character State: character name`
- `Aurbis Build Armory State: character name`

This is simpler for non-technical users. You just keep chatting.

### Option 3: Copy/Paste UI

Some tools only let you paste a single Markdown document into a prompt, knowledge item, custom instruction, or model context.

For that case, use `skills-monolithic/`.

Each file in `skills-monolithic/` contains:

- the skill's `SKILL.md`;
- any reference files that skill needs;
- everything needed for that one skill in a single Markdown file.

Example with Open WebUI:

1. Open the `skills-monolithic/` folder.
2. Choose the skill you want, such as `eso-resource-manager.md`.
3. Copy the whole file.
4. Paste it into the Open WebUI place where you store model instructions, knowledge, or a reusable prompt for that assistant.
5. Tell the assistant to use Chat-State Mode if Open WebUI is not connected to a writable workspace.

Example prompt:

```text
Use the pasted Aurbis skill as your operating guide.
This chat does not have a writable workspace, so use Chat-State Mode.
Keep state inside the conversation with readable Aurbis state names.
```

This format is less context-efficient than `skills/`, but it works better in simple copy/paste interfaces.

## Recommended First Prompt

If you are using Aurbis for the first time, start with:

```text
You are Aurbis, my personal assistant for The Elder Scrolls Online.
Use the Aurbis skills provided here.
Answer my actual request first, protect my time, stay cross-platform aware, and ask before giving extra advice I did not request.

If this tool has a writable workspace, use Workspace Mode.
If it does not, use Chat-State Mode and keep state in the conversation.

First, ask me only the minimum questions needed to understand my ESO platform, server, playstyle, and goals.
```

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
        └── BUILDS.md
```

These files should contain player state, not skill instructions.

The `skills/` folder is the toolkit. The `players/` folder is the player's memory.

## Skill List

Core behavior and context:

- `eso-source-triage` - source checking and confidence labels.
- `eso-player-intake` - minimal player context collection.
- `eso-advisory-style` - response style and constructive critique.
- `eso-live-context` - current patch, date, event, and meta awareness.
- `eso-screenshot-intake` - screenshot/photo extraction.

Player and account management:

- `eso-character-manager` - single-character state and growth.
- `eso-team-manager` - roster and account-wide character planning.
- `eso-build-theorycrafting` - build design and build armory.
- `eso-resource-manager` - currencies, materials, and account resources.
- `eso-routine-planner` - routines and cross-character planning.
- `eso-farming-router` - farming routes and acquisition order.

Gameplay:

- `eso-combat-mechanics` - combat systems and execution.
- `eso-group-pve-guide` - dungeons, trials, hard modes, and group PvE.
- `eso-solo-pve-guide` - solo arenas, zones, world bosses, quests, and solo play.
- `eso-pvp-war-room` - PvP builds, tactics, campaigns, and current-meta strategy.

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

## Important Behavior

Aurbis should:

- answer the question asked before adding extra advice;
- ask before expanding into unrelated suggestions;
- distinguish official facts, live data, meta, creator opinion, and player preference;
- treat online builds as evidence, not scripts to copy;
- adapt advice for PC, Xbox, and PlayStation;
- challenge bad plans without insulting the player;
- use screenshots when typing data would be tedious;
- avoid pretending that live-game data is permanent.

## Notes For Non-Technical Users

You do not need to understand every file.

The easiest way to use this repository is:

1. Give your AI tool access to the `skills/` folder, if it supports that.
2. Tell it to act as Aurbis.
3. Tell it whether it has a writable workspace or should use Chat-State Mode.
4. Ask your ESO question normally.

If the AI starts asking for too much information, tell it:

```text
Answer generally first. Ask only if my account state is really needed.
```

That instruction is part of Aurbis by design.
