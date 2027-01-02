
import pandas as pd
import streamlit as st
from data.loader import save_tickets


def display_priority(priority):
    """Return a text color based on ticket priority."""

    if priority == "P1 - Critical":
        return "color: #DC2626; font-weight: bold"

    elif priority == "P2 - High":
        return "color: #EA580C; font-weight: bold"

    elif priority == "P3 - Normal":
        return "color: #16A34A; font-weight: bold"

    return ""


def display_ticket_table(tickets, customers):

    # Create a lookup dictionary for customer names
    customer_lookup = {
        customer["customer_id"]: customer["name"]
        for customer in customers
    }

    # Define priority sorting order
    priority_order = {
        "P1": 1,
        "P2": 2,
        "P3": 3
    }

    # Transform ticket records into table rows
    ticket_rows = []

    for ticket in tickets:
        priority = ticket["priority"]

        ticket_rows.append({
            "Ticket ID": ticket["ticket_id"],
            "Customer": customer_lookup.get(
                ticket["customer_id"],
                "Unknown Customer"
            ),
            "Ticket": ticket["title"],
            "Category": ticket["category"],
            "Priority": ticket["priority"],
            "Status": ticket["status"],
            "Priority Order": priority_order.get(priority, 99)
        })

    # Convert records into a DataFrame
    ticket_df = pd.DataFrame(ticket_rows)

    # Sort tickets by priority
    ticket_df = ticket_df.sort_values(
        by="Priority Order"
    )

    # Remove the internal sorting column
    ticket_df = ticket_df.drop(columns=["Priority Order"])

    # Convert priority codes into descriptive labels
    ticket_df["Priority"] = ticket_df["Priority"].map({
        "P1": "P1 - Critical",
        "P2": "P2 - High",
        "P3": "P3 - Normal"
    }).fillna("Unknown")

    # Create ticket search field
    search_query = st.text_input(
        "Search Tickets",
        placeholder="Enter ticket ID, customer, or keyword..."
    )

    # Create ticket filters
    col1, col2, col3 = st.columns(3)

    with col1:
        selected_priority = st.selectbox(
            "Filter by Priority",
            ["All", "P1 - Critical", "P2 - High", "P3 - Normal"]
        )

    with col2:
        selected_status = st.selectbox(
            "Filter by Status",
            ["All", "Open", "In Progress", "Resolved"]
        )

    with col3:
        customer_options = ["All"] + sorted(
            customer["name"] for customer in customers
        )

        selected_customer = st.selectbox(
            "Filter by Customer",
            customer_options
        )

    # Apply ticket search
    if search_query:
        search_query = search_query.lower()

        ticket_df = ticket_df[
            ticket_df.astype(str).apply(
                lambda row: row.str.lower().str.contains(
                    search_query,
                    na=False
                ).any(),
                axis=1
            )
        ]

    # Apply priority filter
    if selected_priority != "All":
        ticket_df = ticket_df[
            ticket_df["Priority"] == selected_priority
        ]

    # Apply status filter
    if selected_status != "All":
        ticket_df = ticket_df[
            ticket_df["Status"] == selected_status
        ]

    # Apply customer filter
    if selected_customer != "All":
        ticket_df = ticket_df[
            ticket_df["Customer"] == selected_customer
        ]

    # Display filtered ticket count
    st.caption(f"Showing {len(ticket_df)} tickets")

    # Apply conditional formatting
    styled_ticket_df = ticket_df.style.map(
        display_priority,
        subset=["Priority"]
    )

    # Display the ticket table
    st.dataframe(
        styled_ticket_df,
        use_container_width=True,
        hide_index=True
    )

    # Create ticket selection dropdown
    ticket_options = [
        ticket["ticket_id"] for ticket in tickets
    ]

    selected_ticket = st.selectbox(
        "Select a Ticket to Update",
        ticket_options
    )

    # Find the selected ticket
    selected_ticket_data = next(
        ticket for ticket in tickets
        if ticket["ticket_id"] == selected_ticket
    )

    # Display the current ticket status
    st.write(
        f"Current Status: **{selected_ticket_data['status']}**"
    )
        # Display selected ticket details
        # Display selected ticket details
    with st.expander("View Ticket Details", expanded=True):

        detail_col1, detail_col2 = st.columns(2)

        with detail_col1:
            st.write(f"**Ticket ID:** {selected_ticket_data['ticket_id']}")
            st.write(f"**Customer:** {customer_lookup.get(selected_ticket_data['customer_id'], 'Unknown Customer')}")
            st.write(f"**Category:** {selected_ticket_data['category']}")

        with detail_col2:
            st.write(f"**Priority:** {selected_ticket_data['priority']}")
            st.write(f"**Status:** {selected_ticket_data['status']}")

        st.divider()

        st.write("**Ticket Description**")
        st.write(selected_ticket_data["description"])
        st.write(f"**Status:** {selected_ticket_data['status']}")
    # Create a dropdown for updating ticket status
    status_options = ["Open", "In Progress", "Resolved"]

    new_status = st.selectbox(
        "Update Ticket Status",
        status_options,
        index=status_options.index(
            selected_ticket_data["status"]
        )
    )

    # Create button to update ticket status
    if st.button("Update Ticket Status"):

        if new_status != selected_ticket_data["status"]:
            selected_ticket_data["status"] = new_status

            save_tickets(tickets)

            st.success(
                f"Ticket {selected_ticket} status updated to {new_status}."
            )

            st.rerun()

        else:
            st.info("The ticket is already set to that status.")
