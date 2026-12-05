"""Minimal stand-in for the real p4_env.py, just to verify starter.py's logic
locally against the handout example. The real p4_env.py from Canvas (already
in the user's Downloads) has the full checkers/plots and should be used for
actual grading -- this is only for my own sanity check.
"""

PRIORITY = {"VIP": 0, "Elderly": 1, "Regular": 2}
COMPLETION, ARRIVAL, ABANDON = 0, 1, 2
CLASSES = ["VIP", "Elderly", "Regular"]


class Teller:
    __slots__ = ("name", "service_time")

    def __init__(self, name, service_time):
        self.name, self.service_time = name, service_time

    def __repr__(self):
        return f"Teller({self.name!r}, {self.service_time})"


class Customer:
    __slots__ = ("id", "arrival", "cls")

    def __init__(self, id, arrival, cls):
        self.id, self.arrival, self.cls = id, arrival, cls

    def __repr__(self):
        return f"Customer({self.id!r}, {self.arrival}, {self.cls!r})"


def parse_bank(text):
    tellers, customers, patience = [], [], None
    for no, raw in enumerate(text.splitlines(), 1):
        line = raw.split("#", 1)[0].strip()
        if not line:
            continue
        parts = [p.strip() for p in line.split(",")]
        if parts[0] == "teller" and len(parts) == 3:
            tellers.append(Teller(parts[1], int(parts[2])))
        elif parts[0] == "patience" and len(parts) == 2:
            patience = int(parts[1])
        elif len(parts) == 3 and parts[2] in PRIORITY:
            customers.append(Customer(parts[0], int(parts[1]), parts[2]))
        else:
            raise ValueError(f"line {no}: cannot parse {raw!r}")
    customers.sort(key=lambda c: c.arrival)
    return tellers, customers, patience


class EventLog:
    def __init__(self, keep_events=True):
        self.keep = keep_events
        self.events = []
        self.starts, self.abandons = [], []
        self.arrived = {c: 0 for c in CLASSES}
        self.served = {c: 0 for c in CLASSES}
        self.left = {c: 0 for c in CLASSES}
        self.wait_sum = {c: 0 for c in CLASSES}
        self.busy = {}
        self.last_completion = 0

    def arrival(self, t, c):
        self.arrived[c.cls] += 1
        if self.keep:
            self.events.append((t, "arrival", c.id, None))

    def start(self, t, c, teller):
        self.served[c.cls] += 1
        self.wait_sum[c.cls] += t - c.arrival
        self.starts.append((c.id, t, teller.name))
        if self.keep:
            self.events.append((t, "start", c.id, teller.name))

    def completion(self, t, c, teller):
        self.busy[teller.name] = self.busy.get(teller.name, 0) + teller.service_time
        self.last_completion = max(self.last_completion, t)
        if self.keep:
            self.events.append((t, "completion", c.id, teller.name))

    def abandon(self, t, c):
        self.left[c.cls] += 1
        self.abandons.append((c.id, t))
        if self.keep:
            self.events.append((t, "abandon", c.id, None))

    def summary(self, tellers):
        total = sum(self.arrived.values())
        return {
            "customers": total,
            "served": sum(self.served.values()),
            "abandoned": sum(self.left.values()),
            "avg_wait": {c: (self.wait_sum[c] / self.served[c] if self.served[c] else None) for c in CLASSES},
            "abandonment_rate": (sum(self.left.values()) / total) if total else 0.0,
            "utilization": {t.name: (self.busy.get(t.name, 0) / self.last_completion if self.last_completion else 0.0)
                            for t in tellers},
        }
