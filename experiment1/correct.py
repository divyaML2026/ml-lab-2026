# Roll number: 2026
# Lab: Machine Learning
# Experiment: 1
# Saved on: 29 Dec 2026, 3:00 pm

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

    print("Mean:", mean)

    print("Median:", median)

    print("Mode:", mode)

    print("Variance:", variance)

    print("Standard Deviation:", std_dev)



# Example usage

data = [10, 20, 20, 30, 40, 50]

compute_statistics(data)
