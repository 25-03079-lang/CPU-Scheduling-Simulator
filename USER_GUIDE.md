# User Guide — CPU Scheduling Simulator

## 1. Purpose

The CPU Scheduling Simulator demonstrates four CPU scheduling algorithms: First Come First Serve (FCFS), Shortest Job First (SJF), Shortest Remaining Time First (SRTF), and Round Robin (RR). It calculates process metrics, shows the execution order in a Gantt-style timeline, and compares average performance.

## 2. Requirements

- Python 3.8 or later
- Tkinter for the GUI version
- No third-party packages are required

## 3. Starting the program

Open a terminal in the project folder.

**Console version:**

```bash
python src/main.py
```

**Graphical version:**

```bash
python src/gui.py
```

## 4. Entering process information

For every process, provide:

- **Process ID:** unique identifier, such as P1.
- **Arrival Time (AT):** time when the process enters the ready queue; must be zero or greater.
- **Burst Time (BT):** CPU time required by the process; must be greater than zero.

In the GUI, enter one process per line in this format:

```text
P1, 0, 5
P2, 1, 3
P3, 2, 1
```

In the console version, enter the number of processes and then provide each process's ID, Arrival Time, and Burst Time when prompted.

## 5. Entering the Round Robin time quantum

The program asks for a positive whole-number Time Quantum. The quantum is the maximum continuous CPU time a process may receive during one Round Robin turn. If the process is unfinished, it returns to the ready queue.

## 6. Scheduling algorithms

1. **FCFS:** processes are executed in order of arrival. It is non-preemptive.
2. **SJF:** among arrived processes, the process with the shortest burst time is selected. It is non-preemptive.
3. **SRTF:** the process with the shortest remaining execution time is selected. It is preemptive.
4. **Round Robin:** processes take turns receiving up to the entered time quantum.

## 7. Understanding the results

- **Gantt Chart:** shows the execution order and time interval for each process. IDLE indicates that no process is available.
- **CT (Completion Time):** time when a process finishes.
- **TAT (Turnaround Time):** total time from arrival until completion; `TAT = CT - AT`.
- **WT (Waiting Time):** total time spent waiting; `WT = TAT - BT`.
- **RT (Response Time):** time from arrival until the process first receives the CPU; `RT = First Start Time - AT`.
- **Averages:** arithmetic means of the process metrics for the selected algorithm.

## 8. Algorithm comparison

After all four algorithms finish, the program displays average Turnaround Time, Waiting Time, and Response Time side by side. Lower averages indicate less time spent in the corresponding measure for the entered workload; the best result can differ depending on process arrival and burst times.

## 9. Important reminders

- Use a unique Process ID for every process.
- Arrival Time must be a non-negative whole number.
- Burst Time must be a positive whole number.
- Round Robin Time Quantum must be a positive whole number.
- In the GUI, separate the three values with commas.
- The simulator is for learning and demonstration; it does not schedule actual operating-system processes.

## 10. Running the tests

From the project root:

```bash
python -m unittest discover -s tests -v
```
