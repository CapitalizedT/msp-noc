def classify_ticket(ticket):

    # Combine the ticket title and description
    ticket_text = ( ticket["title"] + " " + ticket["description"] ).lower()

    # Define classification keywords
    classification_rules = {
    "Disk and Storage": ["disk full", "low disk space","disk utilization"],
    "Windows Services": ["active directory", "azure ad", "print spooler", "service down"],
    "Firewall Availability": ["firewall offline", "firewall unavailable", "firewall unreachable"],
    "Switch Availability": ["switch offline", "switch unavailable", "switch unreachable"],
    "Monitoring Infrastructure": ["auvik collector", "collector disconnected", "collector offline"],
    "DHCP": ["failed to locate a dc", "scope is full"],
    "Server Performance": ["high cpu", "high memory"]
}

    # Evaluate ticket text against classification rules
    for category, keywords in classification_rules.items():
        for keyword in keywords:
            if keyword in ticket_text:
                return category

    # Return this if no classification rule matches
    return "Unclassified"
