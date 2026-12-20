#!/usr/bin/env python3
"""Search, order and inspect a Telnyx phone number from the command line."""
import argparse
import json
import os
import urllib.parse
import urllib.request

API = "https://api.telnyx.com/v2"


def call(method, path, body=None):
    token = os.environ.get("TELNYX_API_KEY")
    if not token:
        raise SystemExit("TELNYX_API_KEY is not set")
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(
        API + path,
        data=data,
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
        method=method,
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read())


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--country", default="US")
    ap.add_argument("--state", default="")
    ap.add_argument("--features", default="sms")
    ap.add_argument("--buy", action="store_true", help="order the first result")
    args = ap.parse_args()

    query = {
        "filter[country_code]": args.country,
        "filter[features]": args.features,
        "filter[limit]": "5",
    }
    if args.state:
        query["filter[state]"] = args.state

    found = call("GET", "/available_phone_numbers?" + urllib.parse.urlencode(query))
    numbers = [row["phone_number"] for row in found.get("data", [])]
    print("available:", numbers)
    if not numbers or not args.buy:
        return 0

    order = call("POST", "/number_orders", {"phone_numbers": [{"phone_number": numbers[0]}]})
    print("order:", order["data"]["id"], order["data"]["status"])
    balance = call("GET", "/balance")["data"]
    print("balance:", balance["balance"], balance["currency"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
