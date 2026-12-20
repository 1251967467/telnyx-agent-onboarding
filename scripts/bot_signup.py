#!/usr/bin/env python3
"""Drive the Telnyx bot-signup challenge/response flow."""
import json
import os
import sys
import urllib.request

API = "https://api.telnyx.com/v2"


def post(path, body):
    req = urllib.request.Request(
        API + path,
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return resp.status, json.loads(resp.read())
    except urllib.error.HTTPError as exc:
        return exc.code, json.loads(exc.read() or b"{}")


def main() -> int:
    email = os.environ.get("SIGNUP_EMAIL") or (sys.argv[1] if len(sys.argv) > 1 else "")
    if not email:
        print("usage: SIGNUP_EMAIL=you@example.com bot_signup.py", file=sys.stderr)
        return 2

    _, payload = post("/bot_challenge", {})
    challenge = payload["data"]
    print("challenge_type:", challenge["challenge_type"])
    print("problem:", challenge["problem"])
    answer = input("answer: ").strip()

    status, result = post(
        "/bot_signup",
        {
            "bot_challenge_nonce": challenge["nonce"],
            "bot_challenge_answer": answer,
            "terms_and_conditions_url": challenge["terms_and_conditions_url"],
            "privacy_policy_url": challenge["privacy_policy_url"],
            "email": email,
            "terms_of_service": True,
        },
    )
    print(status, result)
    return 0 if status == 200 else 1


if __name__ == "__main__":
    raise SystemExit(main())
