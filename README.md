# telnyx-agent-onboarding

Minimal Python helpers for the **Telnyx agent (bot) onboarding flow**: solve the
challenge, create the account, grab an API key, then provision a US number.

Reference docs: <https://telnyx.com/agent-signup.md>

## What's here

| Script | Purpose |
| --- | --- |
| `scripts/pow_solver.py` | Solve the `sha256-v1` proof-of-work used by the agent-inbox service |
| `scripts/bot_signup.py` | Request a bot challenge, submit an answer, trigger the magic link |
| `scripts/provision_number.py` | Search available US numbers, order one, print its state |

## Install

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install requests
```

## Usage

```bash
export TELNYX_API_KEY="KEY..."
python3 scripts/provision_number.py --state CA --features sms
```

## Notes

- The bot challenge is a normal reasoning task (math, leet-speak, binary decode…).
  There is no solver binary — you read the problem and answer it.
- The proof-of-work preimage is `challenge + ":" + nonce`, hashed with SHA-256 and
  compared against `difficulty_bits` leading zero bits.
- Magic links are single use: any request consumes them, even a failing one.

MIT licensed.
