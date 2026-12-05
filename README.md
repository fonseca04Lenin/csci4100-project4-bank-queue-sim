# CSCI 4100 Project 4: Bank Queue Simulation

A discrete-event simulation of a bank with several tellers and customers of three
priority classes (VIP, Elderly, Regular). Customers who wait longer than a patience
limit abandon the queue. The event queue is built on a priority queue, implemented
two ways so the two can be compared:

- `MinHeap`: a binary min-heap
- `UnsortedListPQ`: an unsorted list with a linear-scan `delete_min`

## Files

| File | Purpose |
| --- | --- |
| `starter.py` | Solution: `MinHeap`, `UnsortedListPQ`, and the event handlers behind `simulate` |
| `verify.py` | Reproduces the handout example and checks the output exactly |
| `stress_test.py` | 20 randomized trials comparing `MinHeap` against `UnsortedListPQ` |
| `experiment.py` | Doubling experiment that times both priority queues |
| `plot.py` | Draws the timing comparison chart |
| `experiment.csv` / `experiment.png` | Raw timing results and the chart |
| `Project4_Report.pdf` | Written report |
| `p4_env.py` | Local test stub (see below) |

## Note on `p4_env.py`

The `p4_env.py` here is a minimal stand-in used only to check `starter.py` locally.
To run against the real thing, replace it with `p4_env.py` from the course starter kit.

## Usage

```bash
python verify.py        # handout example
python stress_test.py   # randomized comparison
python experiment.py    # timing experiment -> experiment.csv
python plot.py          # chart from experiment.csv -> experiment.png (needs matplotlib)
```

## Reproducing the results

`experiment.py` uses a fixed random seed per size and reports the mean of 3 runs.
Both priority queues are timed at n = 500, 1000, ..., 16000 (doubling). `MinHeap` is
also run up to n = 1,024,000. `UnsortedListPQ` stops at 16,000 because its O(n^2)
behavior would take hours at 10^6. `experiment.csv` holds the table and `experiment.png`
the plot; rerunning the two scripts regenerates both.
