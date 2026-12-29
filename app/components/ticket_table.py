
import pandas as pd
import streamlit as st

def display_ticket_table(tickets, customers):
    # Create a lookup dictionary for customer names
    customer_lookup = {
        customer["customer_id"]: customer["name"]
        for customer in customers
    }

    # Transform ticket records into table rows
    ticket_rows = []
    for ticket in tickets:
        ticket_rows.append({
            "Ticket ID": ticket["ticket_id"],
            "Customer": customer_lookup.get(
                ticket["customer_id"],
                "Unknown Customer"
            ),
            "Ticket": ticket["title"],
            "Category": ticket["category"],
            "Priority": ticket["priority"],
            "Status": ticket["status"]
        })

    # Convert the records into a DataFrame
    ticket_df = pd.DataFrame(ticket_rows)
    # Display the ticket table
    st.dataframe(
        ticket_df,
        use_container_width=True,
        hide_index=True
    )
