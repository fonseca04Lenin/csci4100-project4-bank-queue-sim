"""Project 4: Bank Queue Simulation with a Priority Queue -- your code.

Fill in every TODO (replace `raise NotImplementedError()`). Keep the function names and
arguments so that run_checks.py can test them. Then run:
    python run_checks.py           # tests (handout example + random tests)
    python run_example.py          # full report for data/example.txt (or another input file)
    python run_experiment.py       # doubling experiment, CSV and plot in results/
"""

from p4_env import *


# ============================================================================
# Task 1 — Your own priority queues
# ============================================================================

class MinHeap:
    """Binary min-heap stored in a list."""

    def __init__(self):
        self.Q = []

    def __len__(self):
        return len(self.Q)

    def insert(self, item):
        # append the item
        self.Q.append(item)
        # heapify up: swap it with its parent (i - 1) // 2 while it is smaller
        i = len(self.Q) - 1
        while i > 0:
            parent = (i - 1) // 2
            if self.Q[i] < self.Q[parent]:
                self.Q[i], self.Q[parent] = self.Q[parent], self.Q[i]
                i = parent
            else:
                break

    def delete_min(self):
        # swap the root with the last item and pop the last item (that is the minimum)
        n = len(self.Q)
        self.Q[0], self.Q[n - 1] = self.Q[n - 1], self.Q[0]
        minimum = self.Q.pop()
        n -= 1
        # heapify down from the root: swap with the smaller child while that child is smaller
        i = 0
        while True:
            left, right = 2 * i + 1, 2 * i + 2
            smallest = i
            if left < n and self.Q[left] < self.Q[smallest]:
                smallest = left
            if right < n and self.Q[right] < self.Q[smallest]:
                smallest = right
            if smallest == i:
                break
            self.Q[i], self.Q[smallest] = self.Q[smallest], self.Q[i]
            i = smallest
        # return the minimum
        return minimum


class UnsortedListPQ:
    """Baseline priority queue: an unsorted list."""

    def __init__(self):
        self.items = []

    def __len__(self):
        return len(self.items)

    def insert(self, item):
        # append the item to the list
        self.items.append(item)

    def delete_min(self):
        # find the index of the smallest item with one scan
        best = 0
        for i in range(1, len(self.items)):
            if self.items[i] < self.items[best]:
                best = i
        # swap it with the last item, then pop and return it
        self.items[best], self.items[-1] = self.items[-1], self.items[best]
        return self.items.pop()


# ============================================================================
# Tasks 2–4 — The event-driven simulation
# ============================================================================

class Bank:
    """State of the simulation (provided)."""

    def __init__(self, tellers, customers, patience, PQ, log):
        self.tellers = sorted(tellers, key=lambda t: t.service_time)    # fastest first
        self.customers = customers
        self.patience = patience
        self.events, self.waiting, self.free = PQ(), PQ(), PQ()
        self.status = ["new"] * len(customers)
        self.log = log
        for j, teller in enumerate(self.tellers):
            self.free.insert((teller.service_time, j))


def start_service(bank, t, i, j):
    """Teller j starts serving customer i at minute t."""
    customer, teller = bank.customers[i], bank.tellers[j]
    # set bank.status[i] = "served" and call bank.log.start(t, customer, teller)
    bank.status[i] = "served"
    bank.log.start(t, customer, teller)
    # insert the completion event (t + service time of teller j, COMPLETION, j, i) into bank.events
    bank.events.insert((t + teller.service_time, COMPLETION, j, i))


def on_arrival(bank, t, i):
    """Customer i arrives at minute t."""
    c = bank.customers[i]
    bank.log.arrival(t, c)
    # if a teller is free: take the fastest free teller from bank.free and call start_service
    if len(bank.free):
        _, j = bank.free.delete_min()
        start_service(bank, t, i, j)
    else:
        # otherwise: set the status to "waiting", insert (PRIORITY[c.cls], c.arrival, i) into
        # bank.waiting, and insert the event (t + bank.patience, ABANDON, i, i)
        bank.status[i] = "waiting"
        bank.waiting.insert((PRIORITY[c.cls], c.arrival, i))
        bank.events.insert((t + bank.patience, ABANDON, i, i))


def on_completion(bank, t, j, i):
    """Teller j finishes customer i at minute t."""
    bank.log.completion(t, bank.customers[i], bank.tellers[j])
    # take entries from bank.waiting until you find a customer whose status is still "waiting"
    # (skip customers who left); if you find one: teller j serves that customer now (start_service);
    # otherwise: teller j becomes free: insert (service_time, j) into bank.free
    while len(bank.waiting):
        _, _, k = bank.waiting.delete_min()
        if bank.status[k] == "waiting":
            start_service(bank, t, k, j)
            break
    else:
        bank.free.insert((bank.tellers[j].service_time, j))


def on_abandon(bank, t, i):
    """Customer i's patience ends at minute t."""
    # only if the customer is still "waiting": set the status to "abandoned" and call
    # bank.log.abandon(t, customer); a customer who is already served does nothing
    if bank.status[i] == "waiting":
        bank.status[i] = "abandoned"
        bank.log.abandon(t, bank.customers[i])


def simulate(tellers, customers, patience, PQ=None, keep_events=True):
    """Run the whole simulation and return the EventLog (provided)."""
    PQ = PQ or MinHeap
    log = EventLog(keep_events)
    bank = Bank(tellers, customers, patience, PQ, log)
    for i, c in enumerate(customers):
        bank.events.insert((c.arrival, ARRIVAL, i, i))
    while len(bank.events):
        t, kind, tie, i = bank.events.delete_min()
        if kind == COMPLETION:
            on_completion(bank, t, tie, i)
        elif kind == ARRIVAL:
            on_arrival(bank, t, i)
        else:
            on_abandon(bank, t, i)
    return log
