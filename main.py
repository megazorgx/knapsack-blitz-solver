"""Exact 0/1 knapsack solver.

Reads the only file in /input and writes answers to the matching file in
/output.  Per case it picks the cheapest exact method for the case's shape:
DP over capacities, DP over values, or meet in the middle.
"""

import os
from bisect import bisect_right
from collections import Counter


def _prune_many(items, capacity):
    """Shrink a large item list without changing the optimum.

    For one weight, more copies than fit in the capacity can never be
    taken, so only the most valuable copies of that weight matter.
    Identical items are then folded into binary-split bundles.
    """
    by_weight = {}
    for weight, value in items:
        by_weight.setdefault(weight, []).append(value)
    kept = []
    for weight, values in by_weight.items():
        limit = capacity // weight
        if len(values) > limit:
            values.sort(reverse=True)
            del values[limit:]
        kept.extend((weight, value) for value in values)
    bundled = []
    for (weight, value), count in Counter(kept).items():
        bundle = 1
        while count:
            take = bundle if bundle < count else count
            bundled.append((weight * take, value * take))
            count -= take
            bundle <<= 1
    return bundled


def _dp_capacity(items, capacity):
    dp = [0] * (capacity + 1)
    for weight, value in items:
        dp[weight:] = [
            current if current >= previous + value else previous + value
            for current, previous in zip(dp[weight:], dp)
        ]
    return dp[capacity]


def _dp_value(items, capacity, total_value):
    unreachable = capacity + 1
    dp = [unreachable] * (total_value + 1)
    dp[0] = 0
    for weight, value in items:
        dp[value:] = [
            current if current <= previous + weight else previous + weight
            for current, previous in zip(dp[value:], dp)
        ]
    for value in range(total_value, -1, -1):
        if dp[value] <= capacity:
            return value
    return 0


def _subsets(items, capacity):
    pairs = [(0, 0)]
    for weight, value in items:
        pairs += [
            (total_weight + weight, total_value + value)
            for total_weight, total_value in pairs
            if total_weight + weight <= capacity
        ]
    return pairs


def _meet_in_middle(items, capacity):
    middle = len(items) // 2
    left = _subsets(items[:middle], capacity)
    right = _subsets(items[middle:], capacity)
    right.sort()
    weights = []
    best_values = []
    best = -1
    for weight, value in right:
        if value > best:
            best = value
            weights.append(weight)
            best_values.append(value)
    answer = 0
    left.sort()
    best = -1
    for weight, value in left:
        if value <= best:
            continue
        best = value
        index = bisect_right(weights, capacity - weight) - 1
        total = value + best_values[index]
        if total > answer:
            answer = total
    return answer


def _solve(items, capacity):
    if not items:
        return 0
    total_weight = 0
    total_value = 0
    for weight, value in items:
        total_weight += weight
        total_value += value
    if total_weight <= capacity:
        return total_value
    if len(items) > 600:
        items = _prune_many(items, capacity)
        total_value = sum(value for _, value in items)
    count = len(items)
    capacity_cost = count * (capacity + 1)
    value_cost = count * (total_value + 1)
    if count <= 34 and (1 << (count // 2 + 2)) < min(capacity_cost, value_cost):
        return _meet_in_middle(items, capacity)
    if capacity_cost <= value_cost:
        return _dp_capacity(items, capacity)
    return _dp_value(items, capacity, total_value)


def main():
    names = os.listdir("/input")
    name = names[0]
    with open(os.path.join("/input", name), "rb") as handle:
        numbers = list(map(int, handle.read().split()))
    answers = []
    index = 1
    for _ in range(numbers[0]):
        count = numbers[index]
        capacity = numbers[index + 1]
        index += 2
        items = []
        append = items.append
        for _ in range(count):
            weight = numbers[index]
            value = numbers[index + 1]
            index += 2
            if weight <= capacity and value:
                append((weight, value))
        answers.append(str(_solve(items, capacity)))
    os.makedirs("/output", exist_ok=True)
    stem = name[:-3] if name.endswith(".in") else name
    with open(os.path.join("/output", stem + ".out"), "w") as handle:
        handle.write("\n".join(answers))
        if answers:
            handle.write("\n")


if __name__ == "__main__":
    main()
