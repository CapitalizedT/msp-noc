from engine.ticket_manager import process_ticket

def test_process_ticket():

    ticket = {
        "ticket_id": "INC001",
        "title": "Active Directory service down",
        "description": "The Active Directory service is unavailable."}
    result = process_ticket(ticket)
    assert result["ticket_id"] == "INC001"
    assert result["category"] == "Windows Services"
    assert result["priority"] == "P1"
