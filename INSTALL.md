# Aurbis — Installation Guide

Aurbis is a collection of AI skills that turn Claude into a practical personal assistant for **The Elder Scrolls Online**. It covers builds, combat, crafting, farming, economy, PvE, PvP, lore, guilds, routines, collections, and much more — with the tone of a veteran ESO mentor.

You do **not** need to be a programmer. Pick the setup mode that fits your situation.

---

## Table Of Contents

- [Choose Your Setup Mode](#choose-your-setup-mode)
- [Mode 1 — Claude Project (Recommended)](#mode-1--claude-project-recommended)
- [Mode 2 — Claude Chat Skills](#mode-2--claude-chat-skills)
- [Mode 3 — Coding Agent](#mode-3--coding-agent)
- [Which Skills To Install First](#which-skills-to-install-first)
- [Verify It Works](#verify-it-works)
- [Troubleshooting](#troubleshooting)
- [Updating Skills](#updating-skills)

---

## Choose Your Setup Mode

| Mode | Best For | Data Persistence | Platform |
|------|----------|-------------------|----------|
| **1. Claude Project** | Full experience, remembers your characters between conversations | Artifacts + Project instructions | claude.ai (Pro/Max/Team/Enterprise) |
| **2. Claude Chat Skills** | Quick answers, no account tracking needed | Current conversation only | claude.ai (all plans including Free) |
| **3. Coding Agent** | Developers who want workspace files | Markdown files on disk | Claude Code, Cursor, VS Code, Windsurf, etc. |

---

## Mode 1 — Claude Project (Recommended)

This gives you the best Aurbis experience: persistent character data, cross-session memory, and full skill access.

### Requirements

- A Claude.ai **Pro, Max, Team, or Enterprise** account (Projects require a paid plan).
- The skill ZIP files from `release/zip/`.

### Steps

1. Go to [claude.ai](https://claude.ai) and sign in.
2. In the left sidebar, click **Projects**, then **+ New Project**.
3. Name it (e.g., "Aurbis — ESO Assistant").
4. Open the project. Click the **pencil icon** next to "Project instructions."
5. **Paste the contents** of [`prompts/claude-project-instructions.md`](prompts/claude-project-instructions.md) into the instructions field (everything below the `---` line).
6. Click **Add content** (the knowledge section), then upload all the `.zip` files from `release/zip/`.
7. Start a new conversation inside the project and say hello.

### How Data Persists

- Aurbis uses **artifacts** to create player files (CHARACTER.md, BUILDS.md, etc.) that stay in the conversation.
- Edit the **"Current Player State"** section at the bottom of your Project instructions to store your account summary (platform, CP, character names). This survives across conversations.

---

## Mode 2 — Claude Chat Skills

Use this if you want quick ESO answers without setting up a project. Works on all plans including Free.

### Requirements

- A Claude.ai account.
- Code Execution enabled: Settings > Capabilities > toggle on **Code execution and file creation**.
- The skill ZIP files from `release/zip/`.

### Steps

1. Go to [Customize > Skills](https://claude.ai/customize/skills) (profile picture > Customize > Skills).
2. Click **+**, then **+ Create skill**, then **Upload a skill**.
3. Upload each `.zip` file from `release/zip/`. Toggle each skill **on**.
4. *(Optional)* Go to Settings > Custom Instructions and paste the contents of [`prompts/claude-chat-system-prompt.md`](prompts/claude-chat-system-prompt.md).
5. Start a **new conversation** and try: "What is Briarheart set and where does it drop?"

### Limitations

- Player data lives only in the current conversation (Chat-State Mode).
- No project instructions = no cross-session memory. If you want persistence, use Mode 1.

---

## Mode 3 — Coding Agent

For developers using Claude Code, Cursor, VS Code + Copilot, Windsurf, or similar tools with workspace access.

### Steps

1. Clone or download this repository.
2. Open the workspace in your coding agent.
3. Copy `prompts/coding-agent-instructions.md` to your agent's instructions file (e.g., `.claude/instructions.md`, `.cursorrules`, `copilot-instructions.md`, etc.) or paste it into the agent's system prompt.
4. Create a `players/` directory in the workspace root.
5. Ask Aurbis to help you with your ESO characters.

> **Dev note:** Codex with GPT 5.4 currently delivers the best coding agent experience with Aurbis — it follows skill chaining, identity, and file persistence most reliably.

### How Data Persists

Aurbis writes Markdown files directly to `players/` in your workspace. These files are version-controlled and survive indefinitely.

### Alternative: Monolithic Skills

If your tool does not support ZIP skill upload but accepts a system prompt or knowledge base, use the single-file versions in `skills-monolithic/` (or `release/monolithic/`). Copy the content of any `.md` file and paste it into your tool's custom instructions.

---

## Which Skills To Install First

You do not need all 25 skills at once. Start with the ones that match how you play.

### Starter Pack — Essential

Install these first. They define Aurbis's personality and basic behavior.

| Skill | What It Does |
|-------|-------------|
| `eso-advisory-style` | Sets the expert mentor tone |
| `eso-quick-lookup` | One-shot questions about items, sets, places, currencies, drops |
| `eso-source-triage` | Labels source confidence and flags outdated info |
| `eso-live-context` | Tracks current patch, events, and time-sensitive advice |
| `eso-player-intake` | Collects minimum player info before personalized advice |

### Core Gameplay

| Skill | What It Does |
|-------|-------------|
| `eso-build-theorycrafting` | Designs and records builds from ESO mechanics |
| `eso-combat-mechanics` | Rotations, weaving, buffs, sustain, combat systems |
| `eso-character-manager` | Tracks a single character's state and growth |
| `eso-solo-pve-guide` | Solo arenas, overland, world bosses, Infinite Archive |
| `eso-group-pve-guide` | Dungeons, trials, hard modes, group mechanics |
| `eso-pvp-war-room` | PvP builds, counters, campaign strategy |

### Account Management

| Skill | What It Does |
|-------|-------------|
| `eso-resource-manager` | Tracks gold, currencies, materials |
| `eso-team-manager` | Multi-character roster and account planning |
| `eso-routine-planner` | Daily, weekly, event routines |
| `eso-farming-router` | Farming routes for gear, leads, materials, gold |
| `eso-action-plan-manager` | Staged roadmaps per character |

### Crafting And Economy

| Skill | What It Does |
|-------|-------------|
| `eso-crafting-account-strategy` | Writs, motifs, set stations, crafter roles |
| `eso-crafting-research-planner` | Trait research order and timers |
| `eso-economy-trading` | Prices, guild traders, market behavior |

### Social And Discovery

| Skill | What It Does |
|-------|-------------|
| `eso-guild-social-manager` | Find, evaluate, and track guilds |
| `eso-content-creator-social-manager` | Track ESO creators and channels |
| `eso-addon-platform-support` | PC addons, console limits, UI, keybinds |
| `eso-collection-and-completionist` | Achievements, collectibles, zone completion |
| `eso-lore-quest-guide` | Lore, story order, spoiler-aware quests |
| `eso-screenshot-intake` | Extract game data from screenshots |

---

## Verify It Works

After setup, start a new conversation and try:

```
What is Briarheart set and where does it drop?
```

Aurbis should:
- Introduce itself (first message only).
- Answer with what the set does, where it drops, and practical farming advice.
- Use a confident, direct tone without filler.

If the answer sounds generic, check that `eso-advisory-style` is installed and enabled.

---

## Troubleshooting

### Skills section is not visible in Claude

Enable Code Execution: Settings > Capabilities > toggle on "Code execution and file creation." On Team/Enterprise plans, your admin may need to enable it first.

### Claude does not use the skill

- Check that the skill is toggled **on** in Customize > Skills.
- Start a **new conversation** after enabling a skill.
- If using a Project, make sure you are chatting **inside** the project.

### Upload fails

- Upload the `.zip` file, not a `.md` or folder.
- The ZIP must contain one folder at the root (e.g., `eso-quick-lookup/SKILL.md`).

### Answers lack Aurbis personality

Install `eso-advisory-style`. Without it, Claude uses its default style.

---

## Updating Skills

1. Download the updated `.zip` files.
2. Delete the old version in Customize > Skills (or replace the file in your Project Knowledge).
3. Upload the new `.zip` and toggle it on.

Your conversations and player data are not affected by updating skills.
