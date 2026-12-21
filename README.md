# Awesome Redis

Distinguish a missing key from a persistent cache entry.

## Decision

Set a value with EX 60 and inspect TTL. Compare a subsequent plain SET with SET using KEEPTTL. Decide whether refreshing content should extend its lifetime. Handle the two negative TTL responses before displaying a countdown.

## Reading path

1. [Choose write options](https://redis.io/docs/latest/commands/set/)
2. [Change expiration independently](https://redis.io/docs/latest/commands/expire/)
3. [Interpret TTL responses](https://redis.io/docs/latest/commands/ttl/)

## Reproduce the example

Run `python3 example.py` with Python 3.11 or later. Each assertion below runs offline. A successful run prints `All examples passed`.

```python
def describe(ttl):
    if ttl == -2:
        return "missing"
    if ttl == -1:
        return "persistent"
    if ttl < 0:
        raise ValueError("unexpected TTL")
    return f"{ttl}s"

assert describe(-2) == "missing"
assert describe(-1) == "persistent"
assert describe(0) == "0s"
```

## Limitations

Integer seconds only. No real clock or race between commands. CI checks the Python reference behavior only. External pages and framework integrations require separate verification.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
