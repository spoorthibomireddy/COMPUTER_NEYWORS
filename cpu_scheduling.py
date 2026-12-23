processes = [
    ["P1", 0, 5, 2],
    ["P2", 1, 3, 3],
    ["P3", 2, 8, 1],
    ["P4", 3, 6, 4]
]

def display(name, completion):
    total_wt = 0
    total_tat = 0

    print("\n", name)
    print("PID\tAT\tBT\tPR\tCT\tWT\tTAT")

    for p in processes:
        pid, at, bt, pr = p

        ct = completion[pid]
        tat = ct - at
        wt = tat - bt

        total_wt += wt
        total_tat += tat

        print(pid, at, bt, pr, ct, wt, tat, sep="\t")

    print("\nAverage WT:", total_wt / len(processes))
    print("Average TAT:", total_tat / len(processes))


# FCFS
def fcfs():
    time = 0
    completion = {}

    pending = sorted(processes, key=lambda p: p[1])

    for p in pending:
        time = max(time, p[1])
        time += p[2]
        completion[p[0]] = time

    display("FCFS", completion)


fcfs()