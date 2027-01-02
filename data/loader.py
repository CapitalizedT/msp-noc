import json
from pathlib import Path


# Determine the project root directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent


# Load customer records
def load_customers():
    file_path = PROJECT_ROOT / "data" / "customers.json"

    with open(file_path, "r", encoding="utf-8") as file:
        customers = json.load(file)

    return customers


# Load ticket records
def load_tickets():
    file_path = PROJECT_ROOT / "data" / "tickets.json"

    with open(file_path, "r", encoding="utf-8") as file:
        tickets = json.load(file)

    return tickets


# Save ticket records
def save_tickets(tickets):
    file_path = PROJECT_ROOT / "data" / "tickets.json"

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(tickets, file, indent=4)
