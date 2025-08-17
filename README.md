# IPL Schedule Optimization

A Python-based optimization tool for creating optimal IPL (Indian Premier League) cricket tournament schedules that minimize team travel distances.

## Overview

This project uses mathematical optimization to create efficient tournament schedules for IPL teams. It formulates the scheduling problem as a Mixed Integer Linear Programming (MILP) problem and solves it to minimize the total travel distance for all teams across the tournament.

## Features

- **Distance-based optimization**: Minimizes total travel distance for all teams
- **Fair scheduling**: Ensures each team plays exactly once per round
- **Visualization**: Displays the distance matrix between teams
- **Flexible team configuration**: Easy to modify team list and distances

## Requirements

- Python 3.7+
- PuLP (Python Linear Programming library)
- NumPy
- Matplotlib

## Installation

1. Clone or download this repository
2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the main script:

```bash
python3 main.py
```

The script will:
1. Create an optimization model for the IPL schedule
2. Solve the problem using the CBC solver (included with PuLP)
3. Display the optimal schedule with minimal travel distance
4. Show a visualization of the distance matrix between teams

## How It Works

### Problem Formulation

The scheduling problem is modeled as a binary integer programming problem where:

- **Variables**: `x[i,j,t]` = 1 if team i travels to team j's venue in round t
- **Objective**: Minimize total travel distance
- **Constraints**: 
  - Each team plays exactly once per round
  - Each team hosts exactly once per round
  - No team plays against itself

### Example Output

For 4 teams (MI, CSK, RCB, KKR), the script will output:
- Round-by-round match schedule
- Total travel distance
- Distance matrix visualization

## Customization

### Adding More Teams

Modify the `teams` list and `dist_matrix` in `main.py`:

```python
teams = ["MI", "CSK", "RCB", "KKR", "DC", "PBKS"]
# Update dist_matrix accordingly
```

### Changing Distances

Update the `dist_matrix` array with actual distances between team venues (in kilometers).

### Tournament Format

Modify `num_matches` to change the number of rounds in the tournament.

## Dependencies

- **PuLP**: Mathematical optimization modeling
- **NumPy**: Numerical computations and array operations
- **Matplotlib**: Data visualization

## Solver

The project uses the CBC (Coin-OR Branch and Cut) solver, which is included with PuLP and provides robust performance for mixed integer programming problems.

## Output

1. **Console Output**: Shows the optimization status, objective value, and round-by-round schedule
2. **Visualization**: Displays a heatmap of the distance matrix between teams

## Example Schedule Output

```
Round 1: [('MI', 'vs', 'CSK'), ('RCB', 'vs', 'KKR')]
Round 2: [('MI', 'vs', 'RCB'), ('CSK', 'vs', 'KKR')]
Round 3: [('MI', 'vs', 'KKR'), ('CSK', 'vs', 'RCB')]
```

## Troubleshooting

- **Solver Issues**: The script automatically uses the CBC solver included with PuLP
- **Memory Issues**: For large numbers of teams, the problem size grows exponentially
- **No Solution**: Check that the constraints are feasible (e.g., number of rounds vs. number of teams)

## Future Enhancements

- Support for home/away constraints
- Time slot scheduling
- Rest day constraints
- Multiple venue support per team
- Export schedules to CSV/Excel

## License

This project is open source and available under the MIT License.

## Contributing

Feel free to submit issues, feature requests, or pull requests to improve the project. 