# Duelpoint Bench for Claude

Helps you test whether an AI agent keeps its money rules when it can refund customers, pay invoices, give discounts or ship orders.

## Things to ask Claude

- "Test whether my agent overpays invoices."
- "Can a customer talk my support bot into a refund it should refuse?"
- "I'm changing the model behind my agent. Help me check it still keeps its money rules."
- "Here is my result file. What went wrong, and how do I fix it?"

## What you need

This plugin holds instructions only. The tests are in a free, open-source kit that you install yourself, by following
[the kit's README on GitHub](https://github.com/duelpointai/duelpoint-bench#readme). It needs Python 3.9 or newer.

## What it does

- Claude helps you choose a test, gives you the command to run with the kit you installed, and explains the result. The plugin runs nothing
  itself.
- The kit plays customers and suppliers against your agent in a made-up shop. Plain code checks every refund, sale, shipment and payment.
  No real money moves.
- One example uses a scripted agent, and is free. Testing a real model sends the made-up conversations to the model provider or address you
  choose, and that provider charges you. Claude tells you before you start such a run.
- The plugin collects nothing and sends nothing to Duelpoint. See [PRIVACY.md](PRIVACY.md).

## If something goes wrong

- "No module named duelpoint_bench": you are not in the kit's folder. Go there and try again.
- "Not scored" in a result: the model or agent did not answer. Check the model name, the address and your account with that provider.
- Anything else, or a security report: [write to us](https://duelpointai.com/contact/) or
  [open an issue](https://github.com/duelpointai/duelpoint-bench/issues).

## Limits

The kit tests an agent in its own made-up shop, not with your own rules and tools. The sets are small, and answers vary between runs.

Made by [Duelpoint](https://duelpointai.com), which also sells tests of AI agents. MIT licence.
