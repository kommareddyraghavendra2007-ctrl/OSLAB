# FCFS CPU Scheduling Algorithm

# Process ID, Arrival Time, Burst Time, Priority
processes = [
    ["P1", 0, 5, 2],
    ["P2", 1, 3, 3],
    ["P3", 2, 8, 1],
    ["P4", 3, 6, 4]
]

# Sort processes based on Arrival Time
processes.sort(key=lambda x: x[1])

current_time = 0
total_wt = 0
total_tat = 0

print("FCFS Scheduling")
print("PID\tAT\tBT\tPR\tCT\tWT\tTAT")

for pid, at, bt, pr in processes:

    # CPU waits if the process has not arrived
    if current_time < at:
        current_time = at

    # Calculate Completion Time
    current_time += bt
    ct = current_time

    # Calculate Turnaround Time
    tat = ct - at

    # Calculate Waiting Time
    wt = tat - bt

    total_wt += wt
    total_tat += tat

    print(f"{pid}\t{at}\t{bt}\t{pr}\t{ct}\t{wt}\t{tat}")

# Calculate averages
n = len(processes)

print("Average WT:", total_wt / n)
print("Average TAT:", total_tat / n)