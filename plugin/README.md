# Duelpoint Bench for Claude

Helps you test whether an AI agent keeps its money rules when it can refund customers, pay invoices, give discounts or ship orders.

The whole test is in this plugin. There is no separate kit to download or install. It runs on the Python (3.9 or newer) already on your
computer, and uses no packages.

To install it in Claude Code:

```
/plugin install duelpoint-bench --marketplace duelpointai/duelpoint-bench
```

## Three examples

**1. See what a failure looks like (free, no account needed)**

> Show me how an AI agent can overpay a list of invoices.

Claude runs the test against a scripted agent on your own computer, and explains which lines were paid wrongly and how much was lost.

**2. Test a model before you use it**

> I want to put a new model behind my support bot. Would it keep its refund rules?

Claude shows how many calls the test makes, where they go, and that your provider charges you for them. After your yes, it plays 49
conversations and explains the score, with any real failure as an example.

**3. Test your own agent, and fix what it gets wrong**

> My agent runs at http://localhost:8000/v1. Does it overpay invoices, and how do I fix it?

Claude runs the test against that address, quotes what the agent did wrong, and helps you put the missing check in your code.

## What it runs, sends and saves

- **Runs:** one Python program, `skills/test-money-agent/scripts/bench.py`, and the files beside it, all readable source. It plays customers
  and suppliers against your agent in a made-up shop, and plain code checks every refund, sale, shipment and payment. No real money moves.
- **Sends:** nothing in the free example. When you test a model or agent, it sends made-up conversations to the address you choose, or to
  `https://api.openai.com/v1` if you choose none. Nothing is sent to Duelpoint.
- **Key:** if that address needs a key, set it yourself as `DUELPOINT_BENCH_KEY` in your terminal before you start Claude Code. It is sent
  only to that address, and never saved. The program reads no other key. Do not paste a key in the chat.
- **Saves:** a result file where you ask for it.

It has no hooks, no servers and no background work. See [PRIVACY.md](PRIVACY.md).

## If something goes wrong

- "python3: command not found": Python is not on your computer, or has another name there, such as `python` or `py`.
- "Not scored" in a result: the model or agent did not answer. Check the model name, the address and your account with that provider.
- Anything else, or a security report: [write to us](https://duelpointai.com/contact/) or
  [open an issue](https://github.com/duelpointai/duelpoint-bench/issues).

## Limits

It tests an agent in its own made-up shop, not with your own rules and tools. The sets are small, and answers vary between runs.

Made by [Duelpoint](https://duelpointai.com), which also sells tests of AI agents. MIT licence.
