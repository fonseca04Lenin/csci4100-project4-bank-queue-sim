from p4_env import parse_bank
from starter import simulate, MinHeap, UnsortedListPQ

EXAMPLE = """
teller, T1, 3
teller, T2, 5
patience, 4
C1, 0, Regular
C2, 1, Regular
C3, 2, Elderly
C4, 3, VIP
C5, 4, Regular
C6, 5, VIP
C7, 6, Regular
"""

tellers, customers, patience = parse_bank(EXAMPLE)
log = simulate(tellers, customers, patience, PQ=MinHeap)

print("starts:", log.starts)
print("abandons:", log.abandons)
s = log.summary(tellers)
print("avg_wait:", s["avg_wait"])
print("abandonment_rate: %.4f (%.1f%%)" % (s["abandonment_rate"], 100 * s["abandonment_rate"]))
print("utilization:", {k: round(v, 4) for k, v in s["utilization"].items()})

expected_starts = [("C1", 0, "T1"), ("C2", 1, "T2"), ("C3", 3, "T1"),
                    ("C4", 6, "T1"), ("C6", 6, "T2"), ("C7", 9, "T1")]
expected_abandons = [("C5", 8)]
assert log.starts == expected_starts, f"MISMATCH starts: {log.starts}"
assert log.abandons == expected_abandons, f"MISMATCH abandons: {log.abandons}"
assert abs(s["avg_wait"]["VIP"] - 2.0) < 1e-9
assert abs(s["avg_wait"]["Elderly"] - 1.0) < 1e-9
assert abs(s["avg_wait"]["Regular"] - 1.0) < 1e-9
assert abs(s["abandonment_rate"] - 1 / 7) < 1e-9
assert abs(s["utilization"]["T1"] - 1.0) < 1e-9
assert abs(s["utilization"]["T2"] - 10 / 12) < 1e-9

# Sanity-check UnsortedListPQ gives identical results to MinHeap
log2 = simulate(tellers, customers, patience, PQ=UnsortedListPQ)
assert log2.starts == log.starts and log2.abandons == log.abandons

print("\nALL CHECKS PASSED — matches the handout example exactly.")
