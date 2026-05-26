# FastBox Delivery System

## Project Overview

This project simulates a one-day delivery operation for a fictional logistics company called FastBox.

The system:
- Reads warehouse, agent, and package data from JSON files
- Assigns packages to the nearest delivery agent
- Simulates package deliveries
- Calculates total travel distance
- Computes agent efficiency
- Generates reports in JSON and CSV formats

---

## Features

- JSON data parsing
- Euclidean distance calculation
- Nearest-agent package assignment
- Delivery simulation
- Agent efficiency calculation
- Automatic report generation
- CSV export functionality
- Error handling
- Multiple test case support

---

## Technologies Used

- Python 3
- JSON
- CSV
- Math Module
- OS Module

---

## Distance Formula Used

Euclidean Distance Formula:

d = sqrt((x2 - x1)^2 + (y2 - y1)^2)

---

## Efficiency Formula

Efficiency = Total Distance / Packages Delivered

Lower efficiency value indicates better performance.

---

## Project Structure

fastbox_delivery_system/
│
├── data/
│   ├── base_case.json
│   ├── test_case_1.json
│   ├── test_case_2.json
│   └── ...
│
├── output/
│   ├── report.json
│   └── report.csv
│
├── main.py
├── README.md
└── requirements.txt

---

## Assumptions

1. If two agents are at equal distance, the first encountered agent is selected.

2. One package is delivered at a time.

3. Agent locations remain fixed during simulation.

4. Distances are rounded to two decimal places.

5. Input JSON files are assumed to follow valid structure.

---

## How to Run the Project

### Step 1

Place all JSON files inside the `data/` folder.

### Step 2

Run the program:

```bash
python main.py