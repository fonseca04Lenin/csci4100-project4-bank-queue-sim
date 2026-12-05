import time, random, csv
from p4_env import Teller, Customer
from starter import simulate, MinHeap, UnsortedListPQ

random.seed(4100)

def make_input(n, k=5):
    rng = random.Random(n)
    tellers = [Teller(f"T{j}", rng.randint(2, 10)) for j in range(k)]
    customers = []
    t = 0
    for i in range(n):
        t += rng.randint(0, 2)
        cls = rng.choice(["VIP", "Elderly", "Regular"])
        customers.append(Customer(f"C{i}", t, cls))
    patience = 6
    return tellers, customers, patience

HEAP_SIZES = [15625, 31250, 62500, 125000, 250000]
LIST_SIZES = [500, 1000, 2000, 4000, 8000]

rows = []

print(f"{'n':>10} | {'MinHeap (s)':>14} | {'UnsortedList (s)':>18}")
print("-" * 50)
for i in range(len(LIST_SIZES)):
    n = LIST_SIZES[i]
    data = make_input(n)
    t0 = time.perf_counter()
    simulate(*data, PQ=UnsortedListPQ, keep_events=False)
    list_time = time.perf_counter() - t0

    n2 = HEAP_SIZES[i]
    data2 = make_input(n2)
    t0 = time.perf_counter()
    simulate(*data2, PQ=MinHeap, keep_events=False)
    heap_time = time.perf_counter() - t0

    rows.append({"n_list": n, "list_time": list_time, "n_heap": n2, "heap_time": heap_time})
    print(f"list n={n:>7} -> {list_time:>10.4f}s   |   heap n={n2:>7} -> {heap_time:>10.4f}s")

with open("experiment.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["n_list", "list_time", "n_heap", "heap_time"])
    w.writeheader()
    w.writerows(rows)

print("\nSaved experiment.csv")
