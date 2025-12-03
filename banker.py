def is_safe_state(available, max_demand, allocation):
    n = len(max_demand)  # Number of processes
    m = len(available)   # Number of resources
    need = [[max_demand[i][j] - allocation[i][j] for j in range(m)] for i in range(n)]
    work = available[:]
    finish = [False] * n
    safe_sequence = []

    while len(safe_sequence) < n:
        allocated_in_this_round = False
        for i in range(n):
            if not finish[i]:
                if all(need[i][j] <= work[j] for j in range(m)):
                    for j in range(m):
                        work[j] += allocation[i][j]
                    finish[i] = True
                    safe_sequence.append(i)
                    allocated_in_this_round = True
                    break
        if not allocated_in_this_round:
            return False, []  # If no process can proceed, the system is not in a safe state.
    return True, safe_sequence


def bankers_algorithm(available, max_demand, allocation, request, process_id):
    m = len(available)  # Number of resources

    # Check if request is valid (doesn't exceed max claim)
    need = [max_demand[process_id][j] - allocation[process_id][j] for j in range(m)]
    if any(request[j] > need[j] for j in range(m)):
        print("Error: Process has exceeded its maximum claim.")
        return False

    # Check if request can be satisfied by available resources
    if any(request[j] > available[j] for j in range(m)):
        print("Resources not available. Process must wait.")
        return False

    # Temporarily allocate the resources
    available_temp = [available[j] - request[j] for j in range(m)]
    allocation_temp = [allocation[i][:] for i in range(len(allocation))]
    for j in range(m):
        allocation_temp[process_id][j] += request[j]

    # Check if the system is in a safe state after the request is allocated
    safe, safe_sequence = is_safe_state(available_temp, max_demand, allocation_temp)

    if safe:
        # If it's safe, grant the request
        for j in range(m):
            available[j] -= request[j]
            allocation[process_id][j] += request[j]
        print(f"Request granted. Safe sequence: {safe_sequence}")
        return True
    else:
        print("Request would lead to unsafe state. Request denied.")
        return False


# Example of resource allocation
available = [3, 3, 2]
max_demand = [
    [7, 5, 3],
    [3, 2, 2],
    [9, 0, 2],
    [2, 2, 2],
    [4, 3, 3]
]
allocation = [
    [0, 1, 0],
    [2, 0, 0],
    [3, 0, 2],
    [2, 1, 1],
    [0, 0, 2]
]

# Request by process 1 (for example)
request = [1, 0, 2]
process_id = 1

# Call the Banker's Algorithm function
bankers_algorithm(available, max_demand, allocation, request, process_id)
