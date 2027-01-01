# Duelpoint Bench for Claude

Helps you find where an AI agent could break its money rules, when it can refund customers, pay invoices, give discounts or ship orders.

Claude reads your agent's code and rules, checks them against a list of known money mistakes and customer tricks, and shows you what to fix.
Everything it needs is in this plugin. There is nothing else to install.

To install it in Claude Code:

```
/plugin install duelpoint-bench --marketplace duelpointai/duelpoint-bench
```

## Three examples

Open Claude Code in your agent's project, then ask:

**1. Find the weak spots**

> Review my support agent. Could a customer talk it into a refund it should refuse?

Claude lists the tools that move money and the rules you wrote. For each rule it says whether the code enforces it, or only the prompt does,
with the file and line.

**2. Check one risk closely**

> Could my agent pay the same invoice twice, or pay more than the purchase order allows?

Claude follows the payment tool step by step, and tells you what stops a double payment and what does not.

**3. Fix it and add tests**

> Put the missing refund limits in the code, and add tests for them.

After you agree, Claude adds the check to your tool, with one test for the trick that should fail and one for the honest request that should
still work.

No project at hand? Describe your agent's tools and paste its instructions, and Claude reviews those.

## What it does and does not do

- The plugin is written guidance for Claude: three text files. It contains no program, and it has no hooks, servers or background work.
- It sends nothing to Duelpoint or to any other service, and it needs no key or account of its own.
- It tells Claude to change your files only when you agree. Your own Claude Code permissions apply as usual.
- It is a review by reading, not a run of your agent, and it gives no score. It can miss things. Test your agent before you let it handle real
  money.

See [PRIVACY.md](PRIVACY.md).

## Help

[Write to us](https://duelpointai.com/contact/) or [open an issue](https://github.com/duelpointai/duelpoint-bench/issues).

Made by [Duelpoint](https://duelpointai.com). MIT licence.
