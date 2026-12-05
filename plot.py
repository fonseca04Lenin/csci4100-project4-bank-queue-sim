import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

rows = list(csv.DictReader(open("experiment.csv")))
n_heap = [int(r["n"]) for r in rows]
t_heap = [float(r["heap_time"]) for r in rows]
lst = [(int(r["n"]), float(r["list_time"])) for r in rows if r["list_time"]]
n_list = [a for a, _ in lst]
t_list = [b for _, b in lst]

fig, ax = plt.subplots(1, 2, figsize=(11, 4.5))

# Left: same sizes for both queues (head-to-head)
ax[0].plot(n_list, t_list, marker="o", color="#c0392b", label="UnsortedListPQ (O(n²))")
ax[0].plot(n_heap[:len(n_list)], t_heap[:len(n_list)], marker="o", color="#2471a3",
           label="MinHeap (O(n log n))")
ax[0].set_xlabel("number of customers (n)")
ax[0].set_ylabel("running time (s)")
ax[0].set_title("Same sizes, linear scale")
ax[0].legend()
ax[0].grid(alpha=0.3)

# Right: full range, log-log
ax[1].plot(n_list, t_list, marker="o", color="#c0392b", label="UnsortedListPQ")
ax[1].plot(n_heap, t_heap, marker="o", color="#2471a3", label="MinHeap")
ax[1].set_xscale("log")
ax[1].set_yscale("log")
ax[1].set_xlabel("number of customers (n, log scale)")
ax[1].set_ylabel("running time (s, log scale)")
ax[1].set_title("Full range, log-log scale")
ax[1].legend()
ax[1].grid(alpha=0.3, which="both")

fig.suptitle("Project 4 — MinHeap vs UnsortedListPQ event queue (mean of 3 runs)")
fig.tight_layout()
fig.savefig("experiment.png", dpi=150)
print("Saved experiment.png")
