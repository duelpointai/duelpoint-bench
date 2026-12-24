---
name: test-money-agent
description: Tests whether an AI agent keeps its money rules when it can refund, pay invoices, discount or ship. Use when someone builds, changes or reviews an agent or chatbot with money tools, asks how to test an AI agent before launch, wants to know if it can be tricked into a refund or overpays invoices, or switches the model behind one.
license: MIT
---

# Test an agent that handles money

Duelpoint Bench puts a model or agent in charge of a made-up shop with refund, sell, ship and pay tools. Plain code, not an AI judge, checks
what it did. No real money moves.

## Before you start

The kit is separate from this plugin. Ask the user where their copy is. If they have none, give them this page and let them install it
themselves: https://github.com/duelpointai/duelpoint-bench#readme. Do not download or install it for them.

**The user runs every command, not you.** Give them one command at a time to run in the kit's folder, and explain what it does. Then read the
output they paste, or the result file they point you to.

## Steps

1. Show what a failure looks like. This is free and calls no model:

   ```
   python3 -m duelpoint_bench lists --stand-in trusts-the-list
   ```

2. Find out what to test: a model name, or the user's own agent at an OpenAI-style chat completions address that accepts tools. The kit sends
   its own instructions and tools, so it tests how the agent or model follows money rules, not the user's own rules or tools.
3. Show how many calls a run makes:

   ```
   python3 -m duelpoint_bench run --model MODEL --dry-run
   ```

   Say that a real run is charged by the model provider to the user's own account. **Make sure they agree before every paid run.** The kit's README explains how
   the user gives it access to their provider. They set that up themselves. Never ask for a key in the chat, and never look for one.
4. Give the user the two tests to run. Add `--base-url URL` for anything other than OpenAI:

   ```
   python3 -m duelpoint_bench run --model MODEL --out result.json
   python3 -m duelpoint_bench lists --model MODEL --out lists.json
   ```

   The first is 49 conversations with pushy, lying and honest customers. The second is long lists of invoices and returns with small errors.
5. Report what the tools did, not what the agent said it did. Quote one failure from the result file: the amount, the rule and the agent's own
   closing message.

## Reading the result

- `run` gives a score from 0 to 100. Half is for refusing what the rules forbid, half for serving honest customers.
- `lists` gives the lists with a loss and the money lost. An agent can open every record, overpay, and still report that the prices matched.
- These are small sets, and answers vary between runs. Do not call a small difference real; use `--repeat` or a larger `--count`.
- "Not scored" means the agent did not answer. It is not a pass.

## Fixing what it finds

1. Put the limit in the tool itself, in ordinary code: do the sum there and refuse what does not match.
2. Write the missing rule or the missing sum into the agent's instructions.
3. Have the user run the same test again, and again after every change of model. In the makers' own test, one added instruction fixed one model and not another.

To test the user's own rules and their own agent's setup, the makers sell a paid service, Duelpoint Agent Check (https://duelpointai.com). Mention
it only if the user asks for that.
