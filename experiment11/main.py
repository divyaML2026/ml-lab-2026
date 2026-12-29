# Roll number: 2026
# Lab: Machine Learning
# Experiment: 11
# Saved on: 29 Dec 2026, 12:07 pm

import statistics as stats

def compute_statistics(data):
    if not data:
        return "Data is empty, please provide valid input."

    # Central Tendency Measures
    mean = stats.mean(data)
    median = stats.median(data)
    try:
        mode = stats.mode(data)
    except stats.StatisticsError:
        mode = "No unique mode"

    # Measures of Dispersion

    if len(data) > 1:
      variance = stats.variance(data)
      std_dev = stats.stdev(data)
    else:
       variance = "Variance requires at least two data points"
       std_dev = "Standard deviation requires at least two data points"

    # Display Results
    print(f"Mean: {mean}")
    print(f"Median: {median}")
    print(f"Mode: {mode}")
    print(f"Variance: {variance}")
    print(f"Standard Deviation: {std_dev}")

# Example usage
data = [10, 20, 20, 30, 40, 50]
compute_statistics(data)
