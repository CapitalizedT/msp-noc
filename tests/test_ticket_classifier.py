from engine.ticket_classifier import classify_ticket

def test_disk_and_storage():
    ticket = {
        "title": "Disk full",
        "description": "The server disk is full."
    }
    assert classify_ticket(ticket) == "Disk and Storage"


def test_windows_services():
    ticket = {
        "title": "Active Directory service down",
        "description": "The Active Directory service is unavailable."
    }
    assert classify_ticket(ticket) == "Windows Services"


def test_firewall_availability():
    ticket = {
        "title": "Firewall offline",
        "description": "The firewall is unreachable."
    }
    assert classify_ticket(ticket) == "Firewall Availability"


def test_switch_availability():
    ticket = {
        "title": "Switch offline",
        "description": "The network switch is unavailable."
    }
    assert classify_ticket(ticket) == "Switch Availability"


def test_monitoring_infrastructure():
    ticket = {
        "title": "Auvik collector disconnected",
        "description": "The collector is no longer reporting."
    }
    assert classify_ticket(ticket) == "Monitoring Infrastructure"


def test_dhcp():
    ticket = {
        "title": "DHCP failure",
        "description": "The server failed to locate a DC."
    }
    assert classify_ticket(ticket) == "DHCP"


def test_server_performance():
    ticket = {
        "title": "High CPU utilization",
        "description": "The server is experiencing high CPU usage."
    }
    assert classify_ticket(ticket) == "Server Performance"


def test_unclassified_ticket():
    ticket = {
        "title": "Application access issue",
        "description": "A user cannot access an internal application."
    }
    assert classify_ticket(ticket) == "Unclassified"