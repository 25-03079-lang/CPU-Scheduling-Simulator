"""Tkinter graphical interface for the CPU Scheduling Simulator."""

import tkinter as tk
from tkinter import ttk, messagebox

from scheduling_algorithms import InputValidationError, run_all


class SchedulingGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("CPU Scheduling Simulator")
        self.root.geometry("1000x760")
        self.root.minsize(780, 600)
        self._build()

    def _build(self):
        outer = ttk.Frame(self.root, padding=14)
        outer.pack(fill="both", expand=True)

        ttk.Label(outer, text="CPU SCHEDULING SIMULATOR",
                  font=("Arial", 20, "bold")).pack(anchor="w")
        ttk.Label(outer, text="FCFS • SJF • SRTF • Round Robin",
                  font=("Arial", 10)).pack(anchor="w", pady=(2, 12))

        setup = ttk.LabelFrame(outer, text="Process Input", padding=10)
        setup.pack(fill="x", pady=(0, 10))
        ttk.Label(setup, text="Enter one process per line: Process ID, Arrival Time, Burst Time").pack(anchor="w")
        ttk.Label(setup, text="Example: P1, 0, 5").pack(anchor="w")
        self.process_text = tk.Text(setup, height=7, font=("Courier New", 10))
        self.process_text.pack(fill="x", pady=6)
        self.process_text.insert("1.0", "P1, 0, 5\nP2, 1, 3\nP3, 2, 1")

        controls = ttk.Frame(outer)
        controls.pack(fill="x", pady=(0, 10))
        ttk.Label(controls, text="Round Robin Time Quantum:").pack(side="left")
        self.quantum_var = tk.StringVar(value="2")
        ttk.Entry(controls, textvariable=self.quantum_var, width=8).pack(side="left", padx=8)
        ttk.Button(controls, text="Run All Algorithms", command=self.run).pack(side="left", padx=5)
        ttk.Button(controls, text="Load Sample", command=self.load_sample).pack(side="left", padx=5)
        ttk.Button(controls, text="Clear", command=self.clear).pack(side="left", padx=5)

        output = ttk.LabelFrame(outer, text="Simulation Results", padding=8)
        output.pack(fill="both", expand=True)
        self.output = tk.Text(output, wrap="none", font=("Courier New", 9), state="disabled")
        yscroll = ttk.Scrollbar(output, orient="vertical", command=self.output.yview)
        xscroll = ttk.Scrollbar(output, orient="horizontal", command=self.output.xview)
        self.output.configure(yscrollcommand=yscroll.set, xscrollcommand=xscroll.set)
        self.output.pack(side="top", fill="both", expand=True)
        xscroll.pack(side="bottom", fill="x")
        yscroll.pack(side="right", fill="y")

    def load_sample(self):
        self.process_text.delete("1.0", "end")
        self.process_text.insert("1.0", "P1, 0, 5\nP2, 1, 3\nP3, 2, 1")
        self.quantum_var.set("2")

    def clear(self):
        self.process_text.delete("1.0", "end")
        self.output.configure(state="normal")
        self.output.delete("1.0", "end")
        self.output.configure(state="disabled")

    def _read_processes(self):
        processes = []
        for line_number, line in enumerate(self.process_text.get("1.0", "end").splitlines(), 1):
            if not line.strip():
                continue
            parts = [part.strip() for part in line.split(",")]
            if len(parts) != 3:
                raise InputValidationError(
                    f"Line {line_number}: use the format ProcessID, ArrivalTime, BurstTime."
                )
            try:
                processes.append({"pid": parts[0], "at": int(parts[1]), "bt": int(parts[2])})
            except ValueError:
                raise InputValidationError(f"Line {line_number}: arrival and burst times must be whole numbers.")
        return processes

    def run(self):
        try:
            quantum = int(self.quantum_var.get())
            results = run_all(self._read_processes(), quantum)
            lines = []
            for name, result in results.items():
                lines.extend(["=" * 68, f"{name.upper()} SCHEDULING", "=" * 68])
                lines.append("GANTT: " + " | ".join(
                    f"{pid} [{start}-{end}]" for pid, start, end in result["gantt"]))
                lines.append("")
                lines.append(f"{'PID':<8}{'AT':>6}{'BT':>6}{'CT':>6}{'TAT':>7}{'WT':>6}{'RT':>6}")
                for r in result["results"]:
                    lines.append(f"{r['pid']:<8}{r['at']:>6}{r['bt']:>6}{r['ct']:>6}"
                                 f"{r['tat']:>7}{r['wt']:>6}{r['rt']:>6}")
                a = result["averages"]
                lines.append(f"AVERAGES: CT={a['ct']:.2f}  TAT={a['tat']:.2f}  "
                             f"WT={a['wt']:.2f}  RT={a['rt']:.2f}\n")

            lines.extend(["=" * 68, "ALGORITHM COMPARISON", "=" * 68,
                          f"{'Algorithm':<18}{'Avg TAT':>12}{'Avg WT':>12}{'Avg RT':>12}"])
            for name, result in results.items():
                a = result["averages"]
                lines.append(f"{name:<18}{a['tat']:>12.2f}{a['wt']:>12.2f}{a['rt']:>12.2f}")

            self.output.configure(state="normal")
            self.output.delete("1.0", "end")
            self.output.insert("1.0", "\n".join(lines))
            self.output.configure(state="disabled")
        except (ValueError, InputValidationError) as error:
            messagebox.showerror("Input Error", str(error))


if __name__ == "__main__":
    root = tk.Tk()
    SchedulingGUI(root)
    root.mainloop()
