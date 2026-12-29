from data.loader import load_customers, load_tickets

def test_load_customers():
    customers = load_customers()

    assert len(customers) == 6
    assert customers[0]["name"] == "Northstar Accounting"

def test_load_tickets():
    tickets = load_tickets()

    assert len(tickets) == 6
    assert tickets[0]["ticket_id"] == "INC001"
