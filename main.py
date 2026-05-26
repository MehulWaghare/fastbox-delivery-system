import json
import math
import os
import csv  

# ---------------------------------------------------
# Function to calculate Euclidean distance
# Formula:
# d = sqrt((x2-x1)^2 + (y2-y1)^2)
# ---------------------------------------------------
def calculate_distance(point1, point2):

    return math.sqrt(
        (point2[0] - point1[0]) ** 2 +
        (point2[1] - point1[1]) ** 2
    )


# ---------------------------------------------------
# Function to find nearest agent
# ---------------------------------------------------
def find_nearest_agent(warehouse_location, agents):

    nearest_agent = None
    minimum_distance = float('inf')

    for agent_id, agent_location in agents.items():

        distance = calculate_distance(
            agent_location,
            warehouse_location
        )

        if distance < minimum_distance:

            minimum_distance = distance
            nearest_agent = agent_id

    return nearest_agent, minimum_distance


# ---------------------------------------------------
# Main simulation function
# ---------------------------------------------------
def simulate_delivery(data):

    # ---------------------------------------------------
    # Handle BOTH JSON formats
    # Dictionary format from assignment PDF
    # AND list format from uploaded test cases
    # ---------------------------------------------------

    # Convert warehouses
    if isinstance(data["warehouses"], list):

        warehouses = {
            warehouse["id"]: warehouse["location"]
            for warehouse in data["warehouses"]
        }

    else:
        warehouses = data["warehouses"]

    # Convert agents
    if isinstance(data["agents"], list):

        agents = {
            agent["id"]: agent["location"]
            for agent in data["agents"]
        }

    else:
        agents = data["agents"]

    packages = data["packages"]

    # ---------------------------------------------------
    # Create report dictionary
    # ---------------------------------------------------

    report = {}

    for agent_id in agents:

        report[agent_id] = {
            "packages_delivered": 0,
            "total_distance": 0.0,
            "efficiency": 0.0
        }

    # ---------------------------------------------------
    # Process packages
    # ---------------------------------------------------

    for package in packages:

        package_id = package["id"]

        # Handle both key names
        warehouse_id = (
            package.get("warehouse")
            or package.get("warehouse_id")
        )

        destination = package["destination"]

        warehouse_location = warehouses[warehouse_id]

        # Find nearest agent
        nearest_agent, distance_to_warehouse = (
            find_nearest_agent(
                warehouse_location,
                agents
            )
        )

        # Distance from warehouse to destination
        distance_to_destination = calculate_distance(
            warehouse_location,
            destination
        )

        # Total delivery distance
        total_distance = (
            distance_to_warehouse +
            distance_to_destination
        )

        # Update report
        report[nearest_agent]["packages_delivered"] += 1

        report[nearest_agent]["total_distance"] += (
            total_distance
        )

        # ---------------------------------------------------
        # Print package delivery info
        # ---------------------------------------------------

        print("\n-----------------------------------")
        print(f"Package ID : {package_id}")
        print(f"Warehouse  : {warehouse_id}")
        print(f"Agent      : {nearest_agent}")
        print(
            f"Distance to Warehouse : "
            f"{distance_to_warehouse:.2f}"
        )
        print(
            f"Distance to Destination : "
            f"{distance_to_destination:.2f}"
        )
        print(
            f"Total Delivery Distance : "
            f"{total_distance:.2f}"
        )

    # ---------------------------------------------------
    # Calculate efficiency
    # ---------------------------------------------------

    for agent_id in report:

        delivered = report[agent_id][
            "packages_delivered"
        ]

        total_distance = report[agent_id][
            "total_distance"
        ]

        if delivered > 0:

            efficiency = (
                total_distance / delivered
            )

        else:
            efficiency = 0

        report[agent_id]["total_distance"] = round(
            total_distance,
            2
        )

        report[agent_id]["efficiency"] = round(
            efficiency,
            2
        )

    # ---------------------------------------------------
    # Find best agent
    # Lower efficiency is better
    # ---------------------------------------------------

    active_agents = {

        agent_id: details

        for agent_id, details in report.items()

        if details["packages_delivered"] > 0
    }

    best_agent = min(

        active_agents,

        key=lambda agent:
        active_agents[agent]["efficiency"]
    )

    report["best_agent"] = best_agent

    return report


# ---------------------------------------------------
# Save report to JSON file
# ---------------------------------------------------
def save_report(report):

    os.makedirs("output", exist_ok=True)

    output_path = os.path.join(
        "output",
        "report.json"
    )

    with open(output_path, "w") as file:

        json.dump(
            report,
            file,
            indent=4
        )

    print("\n-----------------------------------")
    print("Report saved successfully!")
    print(f"Location : {output_path}")


# ---------------------------------------------------
# Export report to CSV
# ---------------------------------------------------
def export_to_csv(report):

    csv_file = os.path.join(
        "output",
        "report.csv"
    )

    with open(csv_file, "w", newline="") as file:

        writer = csv.writer(file)

        # Header
        writer.writerow([
            "Agent",
            "Packages Delivered",
            "Total Distance",
            "Efficiency"
        ])

        # Data
        for agent_id, details in report.items():

            if agent_id != "best_agent":

                writer.writerow([
                    agent_id,
                    details["packages_delivered"],
                    details["total_distance"],
                    details["efficiency"]
                ])

    print("\nCSV report exported successfully!")
    print(f"Location : {csv_file}")
        


# ---------------------------------------------------
# Main program
# ---------------------------------------------------
def main():

    print("\n========== FastBox Delivery System ==========")

    file_name = input(
        "\nEnter JSON file name "
        "(example: base_case.json): "
    )

    file_path = os.path.join(
        "data",
        file_name
    )

    try:

        # Read JSON file
        with open(file_path, "r") as file:

            data = json.load(file)

        print("\nJSON file loaded successfully!")

        # Run simulation
        report = simulate_delivery(data)

        # Print final report
        print("\n========== FINAL REPORT ==========")

        print(
            json.dumps(
                report,
                indent=4
            )
        )

        # Save report
        save_report(report)        
        # Export CSV report
        export_to_csv(report)

    except FileNotFoundError:

        print("\nError: File not found!")

    except json.JSONDecodeError:

        print("\nError: Invalid JSON format!")

    except Exception as error:

        print(f"\nUnexpected Error: {error}")


# ---------------------------------------------------
# Run Program
# ---------------------------------------------------
if __name__ == "__main__":
    main()