import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Project: Intelligent Task Offloading in IoV

np.random.seed(42)

print("\n===== IoV TASK OFFLOADING SIMULATION =====")

# Generate vehicle tasks
number_of_tasks = 300

tasks = pd.DataFrame({
    "task_id": range(1, number_of_tasks + 1),
    "task_size": np.random.uniform(1, 100, number_of_tasks),
    "vehicle_distance": np.random.uniform(1, 20, number_of_tasks),
    "vehicle_speed": np.random.uniform(20, 120, number_of_tasks),
    "deadline": np.random.uniform(10, 100, number_of_tasks),
    "edge_load": np.random.uniform(10, 100, number_of_tasks),
    "cloud_load": np.random.uniform(10, 100, number_of_tasks)
})

# Calculate processing time and energy for each option
tasks["local_latency"] = tasks["task_size"] * 0.8
tasks["edge_latency"] = (
    tasks["task_size"] * 0.25
    + tasks["edge_load"] * 0.08
    + tasks["vehicle_distance"] * 0.2
)
tasks["cloud_latency"] = (
    tasks["task_size"] * 0.15
    + tasks["cloud_load"] * 0.05
    + 15
)

# Select the destination with minimum latency
latency_columns = [
    "local_latency",
    "edge_latency",
    "cloud_latency"
]

tasks["decision"] = tasks[latency_columns].idxmin(axis=1)

destination_names = {
    "local_latency": "Local Vehicle",
    "edge_latency": "Edge Server",
    "cloud_latency": "Cloud Server"
}

tasks["offloading_destination"] = tasks["decision"].map(
    destination_names
)

# Display simulation results
print("\nTotal vehicle tasks:", number_of_tasks)

print("\nTask allocation:")
print(tasks["offloading_destination"].value_counts())

print("\nAverage processing latency:")
print(tasks[latency_columns].mean())

# Save results
tasks.to_csv("outputs/task_results.csv", index=False)

# Create visualization
allocation = tasks["offloading_destination"].value_counts()

plt.figure(figsize=(8, 5))
allocation.plot(kind="bar")

plt.title("IoV Task Offloading Distribution")
plt.xlabel("Processing Destination")
plt.ylabel("Number of Tasks")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig("outputs/offloading_distribution.png")
plt.close()
# Performance evaluation

print("\n===== PERFORMANCE EVALUATION =====")

for column in latency_columns:
    print(
        f"{column}: "
        f"{tasks[column].mean():.2f} ms"
    )

print("\n===== TASK ALLOCATION PERCENTAGE =====")

percentage = (
    tasks["offloading_destination"]
    .value_counts(normalize=True) * 100
)

print(percentage.round(2))

# Save performance report

report = pd.DataFrame({
    "Processing Method": latency_columns,
    "Average Latency": [
        tasks[column].mean()
        for column in latency_columns
    ]
})

report.to_csv("outputs/performance_report.csv", index=False)

print("\nPerformance report saved successfully!")
print("\nSimulation completed successfully!")
print("Results saved in the outputs folder.")