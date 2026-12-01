def can_make_total(requests, target):
    reachable = 1  # Bit 0 is set because choosing nobody gives a total of 0.
    target_bit = 1 << target
    keep_bits = (target_bit << 1) - 1

    for amount in requests:
        if amount <= target:
            reachable |= (reachable << amount) & keep_bits
            if reachable & target_bit:
                return True

    return False


if __name__ == "__main__":
    _, target = map(int, input().split())
    requests = map(int, input().split())
    print("YES" if can_make_total(requests, target) else "NO")
