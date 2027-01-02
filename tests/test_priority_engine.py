from engine.priority_engine import determine_priority

def test_disk_and_storage_priority():
    ticket = {
        "title": "Disk full",
        "description": "Server disk utilization is critical."}
    assert determine_priority(ticket, "Disk and Storage") == "P3"

def test_critical_windows_service_priority():
    ticket = {
        "title": "Active Directory service down",
        "description": "Active Directory is unavailable."}
    assert determine_priority(ticket, "Windows Services") == "P1"

def test_noncritical_windows_service_priority():
    ticket = {
        "title": "Background service down",
        "description": "A noncritical Windows service has stopped."}
    assert determine_priority(ticket, "Windows Services") == "P2"

def test_firewall_priority():
    ticket = {
        "title": "Firewall offline",
        "description": "Firewall is unreachable."}
    assert determine_priority(ticket, "Firewall Availability") == "P1"

def test_switch_priority():
    ticket = {
        "title": "Switch offline",
        "description": "Network switch is unavailable."}
    assert determine_priority(ticket, "Switch Availability") == "P1"

def test_monitoring_priority():
    ticket = {
        "title": "Auvik collector disconnected",
        "description": "Collector is offline."}
    assert determine_priority(ticket, "Monitoring Infrastructure") == "P2"

def test_dhcp_priority():
    ticket = {
        "title": "DHCP scope is full",
        "description": "The DHCP scope has run out of available addresses."}
    assert determine_priority(ticket, "DHCP") == "P3"

def test_server_performance_priority():
    ticket = {
        "title": "High CPU utilization",
        "description": "Server CPU usage is elevated."}
    assert determine_priority(ticket, "Server Performance") == "P3"

def test_unknown_category_priority():
    ticket = {
        "title": "Application issue",
        "description": "Application is unavailable."}
    assert determine_priority(ticket, "Unknown") == "Unassigned"