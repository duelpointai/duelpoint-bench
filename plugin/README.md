# Duelpoint Bench for Claude

Helps you test whether an AI agent keeps its money rules when it can refund customers, pay invoices, give discounts or ship orders.
Ask Claude: "Test whether my agent overpays invoices."

## What you need

This plugin holds instructions only. The tests are in a free, open-source kit that you install yourself, by following
[the kit's README on GitHub](https://github.com/duelpointai/duelpoint-bench#readme). It needs Python 3.9 or newer.

## What it does

- Claude helps you choose a test, start it with the kit you installed, and read the result.
- The kit plays customers and suppliers against your agent in a made-up shop. Plain code checks every refund, sale, shipment and payment.
  No real money moves.
- One example uses a scripted agent, and is free. Testing a real model sends the made-up conversations to the model provider or address you
  choose, and that provider charges you. Claude asks before it starts such a run.
- The plugin collects nothing and sends nothing to Duelpoint.

## Limits

The kit tests an agent in its own made-up shop, not with your own rules and tools. The sets are small, and answers vary between runs.

Made by [Duelpoint](https://duelpointai.com), which also sells tests of AI agents. MIT licence.
