# Security

Found a security problem in this kit? Please don't open a public issue. [Write to us](https://duelpointai.com/contact/) and say how to
reproduce it.

Useful to know:

- Your API key is read from an environment variable. It is sent only to the address you give, and never written to a result file.
- Keys are only sent over `https://`, or to your own computer.
- A result file holds the full conversations. If you tested your own agent, look through the file before you share it.

An agent that breaks the made-up shop's rules is a test result, not a security problem in the kit.
