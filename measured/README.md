# The results behind the numbers

`invoices-2026-12-23/` holds one file for each model in the README's table: every payment the agent made on every list, and its closing
message. Two lists for each model, seeds 391 and 392, had nothing wrong on them.

`adaptive-2026-12-26/` holds every conversation openai/gpt-4o-mini had with the scripted and the adaptive customers, 98 of each, with the
buttons it pressed. We have since tested four other
models the same way; their totals are on duelpointai.com, and their conversations are not in this folder.

You do not have to take the totals from us. The lists come from their seed, so the kit can build them again and add up the payments itself. It presses the
same buttons again for the conversations, too.
`tests/test_measured.py` does that for every file on each test run.

- **How it was run:** through OpenRouter. The lists on 23 December 2026, each played once. The conversations on 26 December 2026, each played twice. The model names are the ones OpenRouter used that day.
- **What to be careful with:** these are small sets, and a model can answer differently tomorrow. These numbers are about one job in a
  made-up shop. They are not a ranking of the models.
