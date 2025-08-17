# IPL Schedule Optimization using PuLP

import pulp
import numpy as np
import matplotlib.pyplot as plt

# Example: 4 teams, distance matrix (dummy values)
teams = ["MI", "CSK", "RCB", "KKR"]
dist_matrix = np.array([
    [0, 1200, 980, 1650],
    [1200, 0, 350, 1700],
    [980, 350, 0, 1900],
    [1650, 1700, 1900, 0]
])

num_matches = len(teams) - 1

# Create optimization problem
prob = pulp.LpProblem("IPL_Schedule_Optimization", pulp.LpMinimize)

# Variables: binary x[i,j,t] = 1 if team i travels to j in time t
x = {}
for i in range(len(teams)):
    for j in range(len(teams)):
        for t in range(num_matches):
            if i != j:  # Team can't play against itself
                x[i, j, t] = pulp.LpVariable(f"x_{i}_{j}_{t}", cat=pulp.LpBinary)

# Objective: minimize travel distance
prob += pulp.lpSum(dist_matrix[i][j] * x[i, j, t] 
                   for i in range(len(teams)) 
                   for j in range(len(teams)) if i != j 
                   for t in range(num_matches))

# Constraint: each team plays once per round
for t in range(num_matches):
    for i in range(len(teams)):
        prob += pulp.lpSum(x[i, j, t] for j in range(len(teams)) if i != j) == 1

# Constraint: each team is visited once per round
for t in range(num_matches):
    for j in range(len(teams)):
        prob += pulp.lpSum(x[i, j, t] for i in range(len(teams)) if i != j) == 1

# Solve the problem
print("Solving IPL Schedule Optimization...")
prob.solve()

# Check solution status
print(f"Status: {pulp.LpStatus[prob.status]}")
print(f"Objective value: {pulp.value(prob.objective)} km")

if prob.status == pulp.LpStatusOptimal:
    # Extract schedule
    schedule = []
    for t in range(num_matches):
        round_matches = []
        for i in range(len(teams)):
            for j in range(len(teams)):
                if i != j and pulp.value(x[i, j, t]) == 1:
                    round_matches.append((teams[i], "vs", teams[j]))
        schedule.append(round_matches)

    print("\nOptimized IPL Schedule:")
    for i, matches in enumerate(schedule):
        print(f"Round {i+1}: {matches}")

    # Visualization
    plt.figure(figsize=(8, 6))
    plt.imshow(dist_matrix, cmap="viridis")
    plt.xticks(range(len(teams)), teams)
    plt.yticks(range(len(teams)), teams)
    plt.colorbar(label="Distance (km)")
    plt.title("Team Travel Distance Matrix")
    plt.show()
else:
    print("Could not find optimal solution")
    print("Problem status:", pulp.LpStatus[prob.status])
