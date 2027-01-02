from engine.ticket_classifier import classify_ticket
from engine.priority_engine import determine_priority

def process_ticket(ticket):
    category = classify_ticket(ticket)
    priority = determine_priority(ticket, category)
    return {"ticket_id": ticket["ticket_id"], "category": category, "priority": priority}