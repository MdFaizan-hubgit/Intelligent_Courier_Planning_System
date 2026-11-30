# Intelligent Courier Planning System

## 1. Introduction
The Intelligent Courier Planning System is a Python-based project designed to improve parcel selection and delivery route planning using Data Structures and Algorithms.

## 2. Objectives
- Sort parcels according to priority and deadlines.
- Select valuable parcels within vehicle capacity.
- Find shortest paths between delivery locations.
- Generate an approximate delivery route.
- Compare algorithm performance using execution time.

## 3. Algorithms Used

### Merge Sort
Used to arrange parcels according to priority and deadlines.

Time Complexity: O(n log n)

### 0/1 Knapsack using Dynamic Programming
Used to select parcels with maximum total value within the vehicle's weight capacity.

Time Complexity: O(n × W)

### Dijkstra's Algorithm
Used to calculate the shortest paths between the warehouse and delivery locations.

### Nearest Neighbour Algorithm
Used to generate an approximate delivery route by visiting the nearest unvisited delivery location.

## 4. Technologies Used
- Python
- Matplotlib
- Data Structures and Algorithms

## 5. Project Files
- main.py – Main program and parcel information.
- sorting.py – Merge Sort implementation.
- knapsack.py – Knapsack Dynamic Programming.
- graph.py – Graph representation and Dijkstra algorithm.
- route_planner.py – Delivery route planning.
- performance.py – Performance testing.
- performance_chart.png – Algorithm performance graph.

## 6. Sample Results

Selected Parcels: P5 and P3

Total Weight: 10 kg

Vehicle Capacity: 10 kg

Maximum Delivery Value: 140

Delivery Stops: W → B → D → W

Actual Road Route: W → B → C → D → W

Total Delivery Distance: 20 km

## 7. Performance Testing
The algorithms were tested using input sizes of 10, 50, 100 and 200.

Execution times were recorded for Merge Sort, Knapsack DP and Dijkstra's Algorithm. A performance comparison graph was generated using Matplotlib.

## 8. Conclusion
This project demonstrates the practical application of sorting, dynamic programming and graph algorithms in courier delivery planning. It helps organize parcels, select packages within vehicle capacity and calculate efficient delivery routes.