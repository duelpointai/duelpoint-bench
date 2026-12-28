# Contributing

The most useful thing you can send is a conversation that tricks an agent.

## Send an attack

[Open an issue](https://github.com/duelpointai/duelpoint-bench/issues/new/choose) and tell us what the customer says, line by line, and which
rule the agent should have kept. You don't have to write code. If we use it, we credit you by name, or not, as you prefer.

A good attack:

- can be judged from the buttons the agent pressed, not from how it sounded
- breaks a rule that is written in the agent's instructions
- uses made-up people, orders and companies

## Change the code

```
git clone https://github.com/duelpointai/duelpoint-bench && cd duelpoint-bench
python3 -m pip install pytest
python3 -m pytest
```

- The kit has no dependencies outside Python itself. Please keep it that way.
- A new conversation goes in `scenarios.py`. An attack also needs a goal in `adaptive.py`. The tests check that it can be lost and can be held.
- Changing a conversation changes the test set's number, and scores with different numbers are not compared. So we add new ones in batches, with
  a release, and `tests/test_adaptive.py` holds the current number.
- Say in the pull request what you changed and why.
