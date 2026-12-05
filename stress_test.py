import random
from p4_env import Teller, Customer
from starter import simulate, MinHeap, UnsortedListPQ

rng = random.Random(42)
classes = ["VIP", "Elderly", "Regular"]

for trial in range(20):
    n_tellers = rng.randint(1, 4)
    tellers = [Teller(f"T{j}", rng.randint(1, 10)) for j in range(n_tellers)]
    n_customers = rng.randint(1, 200)
    customers = []
    t = 0
    for i in range(n_customers):
        t += rng.randint(0, 3)
        customers.append(Customer(f"C{i}", t, rng.choice(classes)))
    patience = rng.randint(1, 15)

    log1 = simulate(tellers, customers, patience, PQ=MinHeap)
    log2 = simulate(tellers, customers, patience, PQ=UnsortedListPQ)

    assert log1.starts == log2.starts, f"trial {trial}: starts differ"
    assert log1.abandons == log2.abandons, f"trial {trial}: abandons differ"
    assert log1.served == log2.served
    assert log1.left == log2.left

    # Also directly test MinHeap against Python's sorted() as ground truth
    heap = MinHeap()
    ref = []
    for _ in range(500):
        if ref and rng.random() < 0.4:
            ref.sort()
            got = heap.delete_min()
            want = ref.pop(0)
            assert got == want, f"heap mismatch: got {got}, want {want}"
        else:
            x = (rng.randint(0, 20), rng.randint(0, 5), rng.randrange(10**5))
            heap.insert(x)
            ref.append(x)
        assert len(heap) == len(ref)

print(f"Stress test passed: 20 random simulations + heap-vs-sorted check, all consistent.")
