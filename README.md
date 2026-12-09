# Knapsack Blitz Solver

Exact 0/1 knapsack solver in pure Python (standard library only), built for a
fastest-solver bounty with hidden tests: up to 2,000 cases, 20,000 items per
case, capacity up to 10^18, weights up to 10^12.

## Approach

No single method wins every case, so the solver estimates the cost of each
exact method per case and runs the cheapest:

- **Capacity DP** when W is small
- **Value DP** when total value is small
- **Meet-in-the-middle** with Pareto-pruned halves for n ≤ 30 with huge weights
- **All-fit shortcut** when everything fits

Large inputs are pruned first (per-weight top values) and identical items are
binary-split into bundles. DP updates use slice list comprehensions, which
benchmarked faster than explicit loops.

## Verification

- 600 random cases matched brute-force answers, including huge weights,
  huge capacities, and zero values
- All public examples pass
- Synthetic hidden-test-like suite: ~0.4s total against 15s of combined caps
