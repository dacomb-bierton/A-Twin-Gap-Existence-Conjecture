#!/usr/bin/env python3
from __future__ import annotations
import argparse
import csv
from typing import Optional, Tuple, Set, List

try:
    import gmpy2
    def is_prime(n: int) -> bool:
        return n > 1 and gmpy2.is_prime(n) > 0
except ImportError:
    from sympy import isprime as is_prime

def is_lower_twin(p: int) -> bool:
    return p > 2 and is_prime(p) and is_prime(p + 2)

def next_lower_twin(n: int) -> int:
    if n < 3:
        return 3
    if n % 2 == 0:
        n += 1
    while not is_lower_twin(n):
        n += 2
    return n

def find_productive_gap(t: int, max_d: int) -> Optional[Tuple[int, int, int]]:
    for d in range(6, max_d + 1, 2):
        if not (is_prime(d - 1) or is_prime(d + 1)):
            continue
        if is_lower_twin(t + d) and is_lower_twin(2 * t + d + 1):
            adj = (1 if is_prime(d - 1) else 0) + (2 if is_prime(d + 1) else 0)
            return d, 2 * t + d + 1, adj
    return None

def build_chain(start: int, initial_steps: int, theta: float, out_csv: str) -> List[Tuple]:
    if not is_lower_twin(start):
        print(f"{start} is not a lower twin – advancing …")
        start = next_lower_twin(start)
        print(f"Starting from {start}")

    print(f"\nBuilding chain from {start}  (theta={theta})\n")

    chain = []
    seen: Set[int] = {start}
    current = start
    step = 0

    with open(out_csv, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["step", "t", "d", "C", "adjacency", "d_over_t"])

        def do_one_step() -> bool:
            nonlocal step, current
            # progressive bound: start modest, grow if needed
            base = max(5000, int(current ** theta))
            for attempt, bound in enumerate([base, base * 5, base * 20, base * 100]):
                res = find_productive_gap(current, bound)
                if res is not None:
                    break
            else:
                print(f"Step {step+1}: no productive gap found for t={current} even with large bound")
                return False

            d, C, adj = res
            if C in seen:
                print(f"Step {step+1}: cycle at {C}")
                return False

            step += 1
            ratio = d / current
            chain.append((step, current, d, C, adj, ratio))
            w.writerow([step, current, d, C, adj, f"{ratio:.8e}"])
            f.flush()

            print(f"{step:3d}: t={current:<20} d={d:<10} → C={C}  d/t={ratio:.6e}")

            seen.add(C)
            current = C
            return True

        # first batch
        for _ in range(initial_steps):
            if not do_one_step():
                print(f"\nSaved {len(chain)} steps → {out_csv}")
                return chain

        # keep prompting forever until user stops
        while True:
            print(f"\nCurrent chain length: {len(chain)}")
            print(f"Last term: {current}")
            ans = input("Generate another 5 steps? [y/N] ").strip().lower()
            if ans not in ("y", "yes"):
                break
            for _ in range(5):
                if not do_one_step():
                    break

    print(f"\nSaved {len(chain)} steps → {out_csv}")
    return chain

def main():
    p = argparse.ArgumentParser(description="Twin-Gap generator – interactive continuation")
    p.add_argument("--start", type=int, default=5)
    p.add_argument("--steps", type=int, default=100)
    p.add_argument("--theta", type=float, default=0.6)
    p.add_argument("--out", type=str, default="twin_gap_chain.csv")
    args = p.parse_args()

    build_chain(args.start, args.steps, args.theta, args.out)

if __name__ == "__main__":
    main()