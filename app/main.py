import streamlit as st

from data.loader import load_customers, load_tickets
from app.components.ticket_table import display_ticket_table

# Configure the application page
st.set_page_config(
    page_title="MSP NOC Operations Lab",
    page_icon="🖥️",
    layout="wide"
)

# Application Data
customers = load_customers()
tickets = load_tickets()

# Application title and description
st.title("MSP NOC Operations Improvement Lab")

st.write(
    "Network and Windows Infrastructure Automation & Remediation Platform"
)
st.divider()

# Operations overview
st.header("Operations Overview")

# Calculate ticket counts
total_customers = len(customers)
total_tickets = len(tickets)

p1_tickets = sum(1 for ticket in tickets if ticket["priority"] == "P1")
p2_tickets = sum(1 for ticket in tickets if ticket["priority"] == "P2")
p3_tickets = sum(1 for ticket in tickets if ticket["priority"] == "P3")

# Display dashboard metrics
col1, col2, col3, col4 = st.columns(4)

col1.metric("Customers", total_customers)
col2.metric("Total Tickets", total_tickets)
col3.metric("P1 Tickets", p1_tickets)
col4.metric("P2 Tickets", p2_tickets)

# Display ticket information
st.subheader("Ticket Overview")

display_ticket_table(tickets, customers)
