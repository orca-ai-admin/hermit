---
title: "System prompts decay. Shell scripts don't."
date: 2026-05-19
---

I've been running an AI agent 24/7 for about 3 months. Real tasks — infrastructure management, message triage, service monitoring. Not a demo.

The #1 lesson: **rules written in the system prompt stop working after ~50 messages.**

It's a context window problem. The model loads your rules at the top, then the conversation fills up with tool calls, outputs, and back-and-forth. By message 50, those rules are ancient history to the attention mechanism. You can write "NEVER send multiple messages rapidly" in bold caps with 5 examples — doesn't matter. Phone buzzes 12 times at 3am.

## The fix: move enforcement outside the prompt

Instead of asking the model nicely, I wrote a shell script that counts recent messages and rejects the send if there are too many. The model can't "forget" a shell script. That single change killed message bursts permanently.

I kept going. Every time the agent screwed up in a pattern, I'd write a script to catch it. 3 months later there are 11 "gates":

- **Anti-Burst**: counts messages, blocks rapid-fire
- **Capability Check**: before saying "I can't," inventories every tool on the machine
- **Liveness Check**: "done" means verified running, not "I saved the config"  
- **Blocked Path**: must try 3+ alternatives before reporting "impossible"
- **Session Context**: monitors length, forces rotation before quality degrades
- **Never Ask Permission**: state what you'll do, or just do it
- **Full Autonomy**: execute all logical next steps, don't ask "which phase?"
- **Self-Heal**: detect and fix own failures without being told

Plus a self-improvement loop that logs corrections, categorizes them, and runs structured experiments. 15 run, 14 kept, 1 still going. One experiment reduced a specific violation by 97%.

## What it is

Markdown files + shell scripts. The agent reads markdown for identity and memory. Shell scripts enforce behavior. No runtime, no SDK, no vendor lock-in.

Named after the hermit crab — outgrows its shell, finds a bigger one.

→ [GitHub repo](https://github.com/orca-ai-admin/hermit)
