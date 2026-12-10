import os
from bisect import bisect_right


def solve_capacity(items, cap):
    dp = [0] * (cap + 1)
    for weight, value in items:
        dp[weight:] = [
            old if old >= prev + value else prev + value
            for old, prev in zip(dp[weight:], dp)
        ]
    return dp[cap]


def prune_same_weight(items, cap):
    by_weight = {}
    for weight, value in items:
        by_weight.setdefault(weight, []).append(value)
    kept = []
    for weight, values in by_weight.items():
        values.sort(reverse=True)
        kept.extend((weight, value) for value in values[: cap // weight])
    return kept


def solve_value(items, cap, total_value):
    big = cap + 1
    dp = [big] * (total_value + 1)
    dp[0] = 0
    for weight, value in items:
        dp[value:] = [
            old if old <= prev + weight else prev + weight
            for old, prev in zip(dp[value:], dp)
        ]
    best = 0
    for gained in range(total_value, -1, -1):
        if dp[gained] <= cap:
            best = gained
            break
    return best


def subsets(items, cap):
    pairs = [(0, 0)]
    for weight, value in items:
        pairs += [(w + weight, v + value) for w, v in pairs if w + weight <= cap]
    return pairs


def solve_meet(items, cap):
    half = len(items) // 2
    left = subsets(items[:half], cap)
    right = subsets(items[half:], cap)
    right.sort()
    weights = []
    values = []
    best = -1
    for weight, value in right:
        if value > best:
            weights.append(weight)
            values.append(value)
            best = value
    answer = 0
    for weight, value in left:
        idx = bisect_right(weights, cap - weight) - 1
        total = value + values[idx]
        if total > answer:
            answer = total
    return answer


def solve_case(items, cap):
    usable = [(w, v) for w, v in items if w <= cap and v > 0]
    if not usable:
        return 0
    total_weight = sum(w for w, v in usable)
    total_value = sum(v for w, v in usable)
    if total_weight <= cap:
        return total_value
    n = len(usable)
    cap_cost = n * cap
    value_cost = n * total_value
    if n <= 30 and (1 << ((n + 1) // 2)) * 4 < min(cap_cost, value_cost):
        return solve_meet(usable, cap)
    if cap_cost <= value_cost:
        if n > 8 * (cap + 1):
            usable = prune_same_weight(usable, cap)
        return solve_capacity(usable, cap)
    return solve_value(usable, cap, total_value)


def main():
    names = os.listdir("/input")
    name = names[0]
    with open("/input/" + name, "rb") as handle:
        numbers = list(map(int, handle.read().split()))
    pos = 0
    cases = numbers[pos]
    pos += 1
    answers = []
    for _ in range(cases):
        count = numbers[pos]
        cap = numbers[pos + 1]
        pos += 2
        items = []
        for _ in range(count):
            items.append((numbers[pos], numbers[pos + 1]))
            pos += 2
        answers.append(str(solve_case(items, cap)))
    stem = name[:-3] if name.endswith(".in") else name
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + stem + ".out", "w") as handle:
        handle.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
