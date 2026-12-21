def describe(ttl):
    if ttl == -2:
        return "missing"
    if ttl == -1:
        return "persistent"
    if ttl < 0:
        raise ValueError("unexpected TTL")
    return f"{ttl}s"


if __name__ == "__main__":
    assert describe(-2) == "missing"
    assert describe(-1) == "persistent"
    assert describe(0) == "0s"
    print("All examples passed")
