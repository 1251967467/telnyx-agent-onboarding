#!/usr/bin/env python3
"""Solve the sha256-v1 proof-of-work used by agent-inbox style services."""
import hashlib
import json
import sys
import time


def solve(challenge: str, difficulty_bits: int, max_tries: int = 50_000_000):
    """Return (nonce, seconds) where sha256(f'{challenge}:{nonce}') has N leading zero bits."""
    target = 1 << (256 - difficulty_bits)
    started = time.time()
    for nonce in range(max_tries):
        digest = hashlib.sha256(f"{challenge}:{nonce}".encode()).digest()
        if int.from_bytes(digest, "big") < target:
            return nonce, time.time() - started
    raise RuntimeError("no solution within max_tries")


def main() -> int:
    data = json.load(sys.stdin)
    data = data.get("data", data)
    nonce, secs = solve(data["challenge"], int(data["difficulty_bits"]))
    json.dump(
        {"challenge_id": data["challenge_id"], "nonce": str(nonce), "seconds": round(secs, 2)},
        sys.stdout,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
