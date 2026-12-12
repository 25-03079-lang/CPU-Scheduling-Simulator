# Test Cases and Results — CPU Scheduling Simulator

The following test cases are included to check the main scheduling calculations and input validation. Run the automated suite to verify the current code.

## Test Case 1 — Valid process input

**ID:** TC-001  
**Purpose:** Verify that all algorithms accept valid process information.

**Input:**

| Process | Arrival Time | Burst Time |
|---|---:|---:|
| P1 | 0 | 5 |
| P2 | 1 | 3 |
| P3 | 2 | 1 |

**Round Robin Quantum:** 2

**Expected:** All four algorithms return a result for P1, P2, and P3, including a Gantt timeline and CT, TAT, WT, and RT values.

## Test Case 2 — Different arrival times / CPU idle period

**ID:** TC-002  
**Purpose:** Verify that the simulator records CPU idle time when no process has arrived.

**Input:**

| Process | Arrival Time | Burst Time |
|---|---:|---:|
| P1 | 3 | 2 |
| P2 | 8 | 1 |

**Expected for FCFS:** The timeline includes `IDLE` from 0 to 3 and again from 5 to 8.

## Test Case 3 — Negative arrival time

**ID:** TC-003  
**Purpose:** Verify that a negative Arrival Time is rejected.

**Input:** P1, Arrival Time = -1, Burst Time = 2.

**Expected:** Input validation error explaining that Arrival Time cannot be negative.

## Test Case 4 — Zero burst time

**ID:** TC-004  
**Purpose:** Verify that a Burst Time of zero is rejected.

**Input:** P1, Arrival Time = 0, Burst Time = 0.

**Expected:** Input validation error explaining that Burst Time must be greater than zero.

## Test Case 5 — Negative burst time

**ID:** TC-005  
**Purpose:** Verify that a negative Burst Time is rejected.

**Input:** P1, Arrival Time = 0, Burst Time = -3.

**Expected:** Input validation error explaining that Burst Time must be greater than zero.

## Test Case 6 — Invalid Round Robin quantum

**ID:** TC-006  
**Purpose:** Verify that a zero or negative time quantum is rejected.

**Input:** Time Quantum = 0.

**Expected:** Input validation error explaining that Time Quantum must be greater than zero.

## Test Case 7 — Duplicate Process ID

**ID:** TC-007  
**Purpose:** Verify that duplicate identifiers are rejected because results are keyed by Process ID.

**Input:** Two process rows both use P1.

**Expected:** Input validation error identifying the duplicate Process ID.

## Test Case 8 — Single process

**ID:** TC-008  
**Purpose:** Verify that the algorithms can process a workload containing one process.

**Input:** P1, Arrival Time = 0, Burst Time = 4; Quantum = 2.

**Expected:** All four algorithms return one process result. Completion Time is 4.

## Automated test execution

Run:

```bash
python -m unittest discover -s tests -v
```

The test suite checks FCFS, SJF, SRTF, Round Robin, idle periods, invalid values, duplicate IDs, and the combined algorithm runner.

## Test Case Summary

| Test Case | Scenario | Expected Result |
|---|---|---|
| TC-001 | Valid process input | All algorithms produce results |
| TC-002 | Different arrival times | Idle periods are recorded |
| TC-003 | Negative arrival time | Rejected |
| TC-004 | Zero burst time | Rejected |
| TC-005 | Negative burst time | Rejected |
| TC-006 | Invalid time quantum | Rejected |
| TC-007 | Duplicate Process ID | Rejected |
| TC-008 | Single process | One valid result per algorithm |

**Note:** Test outcomes should be reported as PASS only after running the test suite in the target environment. No screenshot evidence is included in this package.
