def determine_priority(ticket, category):

    # Define critical Windows services
    critical_services = [
        "active directory", "azure ad", "print spooler"
    ]

    # Determine priority based on ticket category
    priority_rules = {
        "Disk and Storage": "P3",
        "Firewall Availability": "P1",
        "Switch Availability": "P1",
        "Monitoring Infrastructure": "P2",
        "DHCP": "P3",
        "Server Performance": "P3"
    }

    # Check Windows service priority separately
    if category == "Windows Services":
        ticket_text = (
            ticket["title"] + " " + ticket["description"]).lower()
        for service in critical_services:
            if service in ticket_text:
                return "P1"
        return "P2"

    return priority_rules.get(category, "Unassigned")