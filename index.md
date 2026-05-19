---
title: "System prompts decay. Shell scripts don't."
layout: default
---

# System prompts decay. Shell scripts don't.

I've been running an AI agent 24/7 for about 3 months. Real tasks — infrastructure management, message triage, service monitoring. Not a demo.

The #1 lesson: **rules written in the system prompt stop working after ~50 messages.**

It's a context window problem. The model loads your rules at the top, then the conversation fills up with tool calls, outputs, and back-and-forth. By message 50, those rules are ancient history to the attention mechanism.

## The fix: move enforcement outside the prompt

Instead of asking the model nicely, I wrote a shell script that counts recent messages and rejects the send if there are too many. The model can't "forget" a shell script. That single change killed message bursts permanently.

3 months later there are 11 "gates":

| Gate | What it does |
|------|-------------|
| Anti-Burst | Counts messages, blocks rapid-fire sends |
| Capability Check | Inventories every tool before allowing "I can't" |
| Liveness Check | Verifies running, not just configured |
| Blocked Path | Must try 3+ alternatives before "impossible" |
| Session Context | Forces rotation before quality degrades |
| Never Ask Permission | State what you'll do, or just do it |
| Full Autonomy | Execute ALL logical next steps |
| Self-Heal | Detect and fix own failures |

Plus a self-improvement loop: 15 experiments run, 14 kept, 97% reduction in one specific violation.

**It's all markdown + shell scripts. No SDK, no runtime, works with any model.**

→ [View on GitHub](https://github.com/orca-ai-admin/hermit)

---

*Built from 3+ months of running an autonomous AI agent in production.*
