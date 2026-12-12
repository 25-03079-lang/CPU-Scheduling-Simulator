"""Console application for the CPU Scheduling Simulator."""

from scheduling_algorithms import InputValidationError, run_all


def read_integer(prompt, minimum):
    while True:
        try:
            value = int(input(prompt))
            if value < minimum:
                print(f"Enter a whole number greater than or equal to {minimum}.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def get_processes():
    count = read_integer("Enter number of processes: ", 1)
    processes = []
    for i in range(count):
        print(f"\nProcess {i + 1}")
        pid = input("Process ID: ").strip()
        at = read_integer("Arrival Time: ", 0)
        bt = read_integer("Burst Time: ", 1)
        processes.append({"pid": pid, "at": at, "bt": bt})
    return processes


def display_result(result):
    print("\n" + "=" * 72)
    print(f"{result['algorithm']} SCHEDULING")
    print("=" * 72)
    print("\nGANTT CHART")
    print(" | ".join(f"{pid} [{start}-{end}]" for pid, start, end in result["gantt"]))
    print("\nPROCESS TABLE")
    print(f"{'PID':<10}{'AT':>7}{'BT':>7}{'CT':>7}{'TAT':>7}{'WT':>7}{'RT':>7}")
    for r in result["results"]:
        print(f"{r['pid']:<10}{r['at']:>7}{r['bt']:>7}{r['ct']:>7}"
              f"{r['tat']:>7}{r['wt']:>7}{r['rt']:>7}")
    print("\nAVERAGES")
    for key, label in (("ct", "Completion Time"), ("tat", "Turnaround Time"),
                       ("wt", "Waiting Time"), ("rt", "Response Time")):
        print(f"Average {label}: {result['averages'][key]:.2f}")


def main():
    print("=" * 58)
    print("             CPU SCHEDULING SIMULATOR")
    print("=" * 58)
    try:
        processes = get_processes()
        quantum = read_integer("\nEnter Round Robin Time Quantum: ", 1)
        results = run_all(processes, quantum)

        for result in results.values():
            display_result(result)

        print("\n" + "=" * 72)
        print("ALGORITHM COMPARISON")
        print("=" * 72)
        print(f"{'Algorithm':<18}{'Avg TAT':>12}{'Avg WT':>12}{'Avg RT':>12}")
        for name, result in results.items():
            avg = result["averages"]
            print(f"{name:<18}{avg['tat']:>12.2f}{avg['wt']:>12.2f}{avg['rt']:>12.2f}")
        print("\nSimulation completed successfully!")
    except (InputValidationError, EOFError) as error:
        print(f"\nInput Error: {error}")


if __name__ == "__main__":
    main()
