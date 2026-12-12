"""Core CPU scheduling algorithms: FCFS, SJF, SRTF, and Round Robin."""

from collections import deque


class InputValidationError(ValueError):
    """Raised when process or scheduling input is invalid."""


def validate_processes(processes):
    if not processes:
        raise InputValidationError("At least one process is required.")

    seen = set()
    cleaned = []
    for item in processes:
        pid = str(item.get("pid", "")).strip()
        if not pid:
            raise InputValidationError("Process ID cannot be empty.")
        if pid in seen:
            raise InputValidationError(f"Duplicate Process ID: {pid}")
        seen.add(pid)

        try:
            at = int(item["at"])
            bt = int(item["bt"])
        except (KeyError, TypeError, ValueError):
            raise InputValidationError("Arrival Time and Burst Time must be whole numbers.")

        if at < 0:
            raise InputValidationError(f"Arrival Time for {pid} cannot be negative.")
        if bt <= 0:
            raise InputValidationError(f"Burst Time for {pid} must be greater than zero.")

        cleaned.append({"pid": pid, "at": at, "bt": bt})
    return cleaned


def _metrics(processes, completion, first_start):
    rows = []
    for p in processes:
        pid = p["pid"]
        ct = completion[pid]
        tat = ct - p["at"]
        wt = tat - p["bt"]
        rt = first_start[pid] - p["at"]
        rows.append({
            "pid": pid, "at": p["at"], "bt": p["bt"],
            "ct": ct, "tat": tat, "wt": wt, "rt": rt
        })
    return rows


def _result(name, processes, completion, first_start, gantt):
    rows = _metrics(processes, completion, first_start)
    count = len(rows)
    averages = {
        key: sum(row[key] for row in rows) / count
        for key in ("ct", "tat", "wt", "rt")
    }
    return {"algorithm": name, "results": rows, "gantt": gantt, "averages": averages}


def fcfs(processes):
    processes = validate_processes(processes)
    ordered = sorted(processes, key=lambda p: (p["at"], p["pid"]))
    time, completion, first_start, gantt = 0, {}, {}, []

    for p in ordered:
        if time < p["at"]:
            gantt.append(("IDLE", time, p["at"]))
            time = p["at"]
        first_start[p["pid"]] = time
        start = time
        time += p["bt"]
        completion[p["pid"]] = time
        gantt.append((p["pid"], start, time))

    return _result("FCFS", processes, completion, first_start, gantt)


def sjf(processes):
    processes = validate_processes(processes)
    time, completed, completion, first_start, gantt = 0, set(), {}, {}, []

    while len(completed) < len(processes):
        available = [p for p in processes if p["at"] <= time and p["pid"] not in completed]
        if not available:
            next_time = min(p["at"] for p in processes if p["pid"] not in completed)
            gantt.append(("IDLE", time, next_time))
            time = next_time
            continue

        p = min(available, key=lambda x: (x["bt"], x["at"], x["pid"]))
        pid = p["pid"]
        first_start[pid] = time
        start = time
        time += p["bt"]
        completion[pid] = time
        completed.add(pid)
        gantt.append((pid, start, time))

    return _result("SJF", processes, completion, first_start, gantt)


def srtf(processes):
    processes = validate_processes(processes)
    remaining = {p["pid"]: p["bt"] for p in processes}
    completion, first_start, gantt = {}, {}, []
    time, completed, current, segment_start = 0, 0, None, 0

    while completed < len(processes):
        available = [p for p in processes if p["at"] <= time and remaining[p["pid"]] > 0]
        if not available:
            if current is not None:
                gantt.append((current, segment_start, time))
                current = None
            next_time = min(p["at"] for p in processes if remaining[p["pid"]] > 0)
            gantt.append(("IDLE", time, next_time))
            time = next_time
            continue

        p = min(available, key=lambda x: (remaining[x["pid"]], x["at"], x["pid"]))
        pid = p["pid"]

        if pid != current:
            if current is not None:
                gantt.append((current, segment_start, time))
            current, segment_start = pid, time

        if pid not in first_start:
            first_start[pid] = time

        remaining[pid] -= 1
        time += 1

        if remaining[pid] == 0:
            completion[pid] = time
            completed += 1
            gantt.append((current, segment_start, time))
            current = None

    return _result("SRTF", processes, completion, first_start, gantt)


def round_robin(processes, quantum):
    processes = validate_processes(processes)
    try:
        quantum = int(quantum)
    except (TypeError, ValueError):
        raise InputValidationError("Time Quantum must be a whole number.")
    if quantum <= 0:
        raise InputValidationError("Time Quantum must be greater than zero.")

    ordered = sorted(processes, key=lambda p: (p["at"], p["pid"]))
    remaining = {p["pid"]: p["bt"] for p in processes}
    completion, first_start, gantt = {}, {}, []
    queue = deque()
    time, index, completed = 0, 0, 0

    while completed < len(processes):
        while index < len(ordered) and ordered[index]["at"] <= time:
            queue.append(ordered[index]["pid"])
            index += 1

        if not queue:
            next_time = ordered[index]["at"]
            gantt.append(("IDLE", time, next_time))
            time = next_time
            continue

        pid = queue.popleft()
        if pid not in first_start:
            first_start[pid] = time

        start = time
        run_for = min(quantum, remaining[pid])
        time += run_for
        remaining[pid] -= run_for
        gantt.append((pid, start, time))

        while index < len(ordered) and ordered[index]["at"] <= time:
            queue.append(ordered[index]["pid"])
            index += 1

        if remaining[pid] > 0:
            queue.append(pid)
        else:
            completion[pid] = time
            completed += 1

    return _result("Round Robin", processes, completion, first_start, gantt)


def run_all(processes, quantum):
    """Run all four algorithms using the same process data."""
    validated = validate_processes(processes)
    return {
        "FCFS": fcfs(validated),
        "SJF": sjf(validated),
        "SRTF": srtf(validated),
        "Round Robin": round_robin(validated, quantum),
    }
