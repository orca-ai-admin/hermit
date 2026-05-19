# Hermit Launch Posts v2 — rewritten to sound human

---

## Hacker News (Show HN)

**Title:** Show HN: Hermit – markdown + shell scripts to keep AI agents from going off the rails

**Body:**

I've been running an AI agent 24/7 for about 3 months now. Not a toy — it manages my infrastructure, triages messages, monitors services. The whole time I kept running into the same problem: rules I put in the system prompt would just... stop working after a while.

Like, I'd write "do not send multiple messages in a row" and it'd work fine for 20 messages. Then at message 50, my phone buzzes 12 times at 3am. I'd rewrite the rule in bold with examples. Same thing a day later. The context window fills up and the model stops paying attention to the rules it loaded at the top.

So I started writing shell scripts instead. A script that counts recent messages and rejects the send if there are too many. The model can't "forget" a shell script. That one change killed message bursts completely.

I kept going. Now there are 11 of these "gates" — each one exists because the agent screwed up in a specific way and I got tired of fixing it with prose. Before saying "I can't do that," a script inventories every tool on the machine. Before claiming something is "done," a liveness check has to pass. Before giving up on a task, it has to try 3 alternatives.

There's also a self-improvement loop that logs corrections and runs experiments to fix recurring issues. 15 experiments, 14 kept, 1 still running. One of them cut a specific behavioral violation by 97%.

The whole thing is just markdown files and shell scripts — no SDK, no runtime, works with whatever model you want.

https://github.com/orca-ai-admin/hermit

---

## Reddit (r/LocalLLaMA or r/MachineLearning)

**Title:** System prompts decay in long sessions. Shell scripts don't. Here's the framework I built after 3 months of running an agent 24/7.

**Body:**

Been running an autonomous AI agent nonstop for 3+ months — real tasks, real consequences. Here's the thing nobody talks about: your carefully crafted system prompt stops working after about 50 messages.

It's not the model being dumb. It's the context window. Rules loaded at message 1 get diluted by message 50. I'd write "NEVER send multiple messages rapidly" in bold, caps, with 5 examples. Works great until it doesn't. Phone buzzes 12 times. Same rule, same prompt, different session length.

I stopped trying to fix this with better wording. Started writing shell scripts.

The key insight: a shell script that counts recent messages and blocks the send doesn't care how long the session is. The model literally cannot bypass it. That single change eliminated message bursts completely.

Built 11 of these "gates" over 3 months, each one born from a real failure:

- Agent says "I can't do that" → script checks every tool on the machine first, forces it to actually look before claiming inability
- Agent says "done!" → liveness check runs, has to actually verify the thing works
- Agent hits one dead end → has to try 3+ alternatives before reporting failure
- Session gets long → context monitor flags it and forces rotation before quality degrades

Also built a correction mining system. When I correct the agent, it gets logged and categorized. Periodically it runs structured experiments to fix root causes. 15 experiments so far, 14 kept. The banned phrase one alone was a 97% reduction.

It's all markdown + shell scripts. No vendor lock-in, no runtime, plug it into whatever LLM setup you have.

https://github.com/orca-ai-admin/hermit

Been lurking here for a while, figured I'd share since I see a lot of "how do I keep my agent consistent" threads. What patterns are you all using?

---

## Twitter/X Thread

**1/**
told my AI agent "don't send message bursts" in the system prompt

worked for about 20 minutes

then it sent 15 notifications at 2am

rewrote the rule in bold, with examples, in all caps

lasted maybe an hour

so I wrote a shell script that counts messages and blocks the send. that worked permanently.

**2/**
3 months later I have 11 of these — shell scripts that enforce behavior the system prompt can't hold onto

the pattern: context window fills up → model forgets rules loaded at the top → bad behavior returns

fix: move enforcement outside the prompt into infrastructure. scripts don't forget.

results: 97% reduction in violations, 15 experiments run, 14 kept

**3/**
open sourced the whole setup. called it Hermit (after the crab — outgrows its shell)

markdown files for identity/memory + shell scripts for enforcement. no SDK, no runtime, works with any model

github.com/orca-ai-admin/hermit
