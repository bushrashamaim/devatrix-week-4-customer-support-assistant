import sys
import json
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import streamlit as st

from assistant import (
    answer_policy,
    lookup_order,
    create_ticket_draft,
    approve_ticket
)


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Customer Support Assistant",
    page_icon="🛍️",
    layout="wide"
)

st.title("🛍️ Customer Support & Operations Assistant")

st.caption("Devatrix Week 4 & Week 5 Capstone")

st.warning(
    "Demo Prototype: Uses synthetic data. "
    "Order lookups are read-only. "
    "Ticket drafts are stored in session only. "
    "Tickets are never sent automatically. "
    "Human approval is required."
)


# --------------------------------------------------
# SESSION STATE INITIALIZATION
# --------------------------------------------------

if "ticket" not in st.session_state:
    st.session_state.ticket = None

if "approved_tickets" not in st.session_state:
    st.session_state.approved_tickets = []


# --------------------------------------------------
# MAIN TABS
# --------------------------------------------------

policy_tab, order_tab, ticket_tab = st.tabs(
    [
        "📚 Policy Q&A",
        "📦 Order Lookup",
        "📝 Ticket Draft"
    ]
)


# --------------------------------------------------
# POLICY Q&A
# --------------------------------------------------

with policy_tab:

    st.subheader("Ask a policy question")

    question = st.text_input(
        "Your question",
        placeholder="How long does standard delivery take?"
    )

    if st.button("Find policy answer", key="policy"):

        result = answer_policy(question)

        st.write(result["answer"])

        if result["source"]:

            st.caption(
                f"Source: {result['source']}"
            )

        else:

            st.info(
                "No policy citation available. "
                "Escalate to a human agent."
            )


# --------------------------------------------------
# ORDER LOOKUP
# --------------------------------------------------

with order_tab:

    st.subheader("Read-only order lookup")

    order_id = st.text_input(
        "Order ID",
        placeholder="ORD-1007"
    )

    if st.button("Look up order", key="order"):

        row = lookup_order(order_id)

        if row:

            st.success(
                "Matching synthetic order found."
            )

            st.table(row)

        else:

            st.error(
                "Order not found. Check the order ID."
            )

    st.caption(
        "This feature only reads data/orders.csv; "
        "it cannot edit an order."
    )


# --------------------------------------------------
# TICKET DRAFT
# --------------------------------------------------

with ticket_tab:

    st.subheader("Prepare a support-ticket draft")

    with st.form("ticket_form"):

        t_order = st.text_input(
            "Order ID (optional)"
        )

        t_name = st.text_input(
            "Customer name"
        )

        category = st.selectbox(
            "Issue category",
            [
                "Delivery",
                "Return enquiry",
                "Warranty",
                "Product question",
                "General enquiry"
            ]
        )

        message = st.text_area(
            "Customer message"
        )

        response = st.text_area(
            "Suggested response"
        )

        submitted = st.form_submit_button(
            "Create draft"
        )

    if submitted:

        st.session_state.ticket = create_ticket_draft(
            t_order,
            t_name,
            category,
            message,
            response
        )

    # Display current ticket

    if st.session_state.ticket is not None:

        ticket = st.session_state.ticket

        st.subheader("Ticket Preview")

        st.json(ticket)

        approval = st.checkbox(
            "I have reviewed this draft and explicitly approve it (session only).",
            key="approval_checkbox"
        )

        if st.button("Apply approval decision"):

            updated_ticket = approve_ticket(
                ticket,
                approval
            )

            st.session_state.ticket = updated_ticket

            # Add approved tickets to session only

            if updated_ticket.get("approved") is True:

                existing = st.session_state.approved_tickets

                # Avoid adding the same ticket repeatedly
                existing_index = next(
                    (
                        index
                        for index, item in enumerate(existing)
                        if item.get("order_id") == updated_ticket.get("order_id")
                        and item.get("customer_name") == updated_ticket.get("customer_name")
                        and item.get("issue_category") == updated_ticket.get("issue_category")
                        and item.get("customer_message") == updated_ticket.get("customer_message")
                    ),
                    None
                )

                if existing_index is None:

                    st.session_state.approved_tickets.append(
                        updated_ticket
                    )

                else:

                    existing[existing_index] = updated_ticket

                st.success(
                    "APPROVED IN SESSION - NOT SENT"
                )

            else:

                st.warning(
                    "DRAFT - NOT SENT. Approval was not granted."
                )

        st.info(
            "Approval is a demonstration only. "
            "Nothing is sent to a ticketing system "
            "or communicated to a customer."
        )

    # --------------------------------------------------
    # APPROVED TICKETS SESSION MANAGEMENT
    # --------------------------------------------------

    st.divider()

    st.subheader("Approved Demo Tickets")

    approved_tickets = st.session_state.approved_tickets

    if approved_tickets:

        st.success(
            f"{len(approved_tickets)} approved ticket(s) stored in this session."
        )

        for index, saved_ticket in enumerate(
            approved_tickets,
            start=1
        ):

            with st.expander(
                f"Approved Ticket {index}"
            ):

                st.json(saved_ticket)

        # Download approved tickets

        json_data = json.dumps(
            approved_tickets,
            indent=4
        )

        st.download_button(
            label="⬇️ Download Approved Tickets (JSON)",
            data=json_data,
            file_name="approved_demo_tickets.json",
            mime="application/json"
        )

        # Reset session tickets

        if st.button(
            "🗑️ Reset Approved Tickets"
        ):

            st.session_state.approved_tickets = []

            st.success(
                "Approved demo tickets cleared from this session."
            )

            st.rerun()

    else:

        st.info(
            "No approved tickets available in this session yet."
        )


# --------------------------------------------------
# SAFETY NOTICE
# --------------------------------------------------

st.divider()

st.caption(
    "Demo only | Synthetic data | Read-only order lookup | "
    "Session-only ticket storage | No automatic sending"
)