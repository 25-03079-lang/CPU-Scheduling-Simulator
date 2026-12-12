# CPU Scheduling Simulator

A Python 3 project that simulates four CPU scheduling algorithms: First Come First Serve (FCFS), Shortest Job First (SJF), Shortest Remaining Time First (SRTF), and Round Robin (RR).

The simulator accepts process IDs, arrival times, burst times, and a Round Robin time quantum. It computes Completion Time (CT), Turnaround Time (TAT), Waiting Time (WT), and Response Time (RT), displays a Gantt-style execution timeline, and compares average performance.

## Features

- Console application and Tkinter graphical interface
- FCFS, non-preemptive SJF, preemptive SRTF, and Round Robin
- Gantt-style execution timeline, including CPU idle periods
- CT, TAT, WT, and RT calculations
- Average metric comparison
- Input validation for empty/duplicate IDs, invalid arrival/burst values, and invalid time quantum
- Automated unit tests
- No third-party Python packages required

## Project structure

```text
CPU_Scheduling_Simulator/
├── README.md
├── src/
│   ├── scheduling_algorithms.py
│   ├── main.py
│   └── gui.py
├── tests/
│   └── test_scheduling_algorithms.py
└── docs/
    ├── USER_GUIDE.md
    ├── TEST_CASES.md
    └── PRESENTATION_OUTLINE.md
```

## Requirements

- Python 3.8 or later
- Tkinter for the graphical interface (commonly included with desktop Python installations)

## Run the console version

From the project root:

```bash
python src/main.py
```

## Run the graphical interface

```bash
python src/gui.py
```

Enter one process per line using this format:

```text
ProcessID, ArrivalTime, BurstTime
```

Example:

```text
P1, 0, 5
P2, 1, 3
P3, 2, 1
```

Then enter a positive Round Robin time quantum and select **Run All Algorithms**.

## Run automated tests

```bash
python -m unittest discover -s tests -v
```

## Metric formulas

- Completion Time (CT): time when the process finishes.
- Turnaround Time (TAT): `CT - Arrival Time`.
- Waiting Time (WT): `TAT - Burst Time`.
- Response Time (RT): `First Start Time - Arrival Time`.

## Notes

- Each Process ID must be unique.
- Arrival Time must be zero or greater.
- Burst Time and Round Robin Time Quantum must be greater than zero.
- The simulator is an educational model. It does not control a real operating-system CPU.
