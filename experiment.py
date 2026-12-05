import time, csv
import random
from p4_env import Teller, Customer
from starter import simulate, MinHeap, UnsortedListPQ

RUNS = 3                                   # average of 3 runs per size
SIZES = [500 * 2 ** k for k in range(12)]  # 500 ... 1,024,000 (doubles each time)
LIST_MAX = 16000                           # unsorted list is O(n^2): too slow beyond this


def make_input(n, k=5):
    rng = random.Random(n)                 # fixed seed per size
    tellers = [Teller(f"T{j}", rng.randint(2, 10)) for j in range(k)]
    customers = []
    t = 0
    for i in range(n):
        t += rng.randint(0, 2)
        cls = rng.choice(["VIP", "Elderly", "Regular"])
        customers.append(Customer(f"C{i}", t, cls))
    return tellers, customers, 6


def avg_time(n, PQ):
    total = 0.0
    for _ in range(RUNS):
        data = make_input(n)               # fresh input each run
        t0 = time.perf_counter()
        simulate(*data, PQ=PQ, keep_events=False)
        total += time.perf_counter() - t0
    return total / RUNS


rows = []
print(f"{'n':>10} | {'MinHeap (s)':>12} | {'UnsortedList (s)':>16}")
print("-" * 46)
for n in SIZES:
    heap_time = avg_time(n, MinHeap)
    list_time = avg_time(n, UnsortedListPQ) if n <= LIST_MAX else None
    rows.append({"n": n, "heap_time": heap_time,
                 "list_time": "" if list_time is None else list_time})
    ls = f"{list_time:16.4f}" if list_time is not None else f"{'-':>16}"
    print(f"{n:>10} | {heap_time:12.4f} | {ls}", flush=True)

with open("experiment.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["n", "heap_time", "list_time"])
    w.writeheader()
    w.writerows(rows)
print("\nSaved experiment.csv")
