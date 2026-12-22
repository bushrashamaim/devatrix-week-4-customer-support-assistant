import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

import streamlit as st
from assistant import answer_policy, lookup_order, create_ticket_draft, approve_ticket

st.set_page_config(page_title="Customer Support Assistant", page_icon="🛍️", layout="wide")
st.title("🛍️ Customer Support & Operations Assistant")
st.caption("Devatrix Week 4 Capstone • Part 1 • Synthetic-data prototype")
st.warning("Demo only: fictional data. Order lookup is read-only. Ticket drafts are never sent. Human review is required.")

policy_tab, order_tab, ticket_tab = st.tabs(["📚 Policy Q&A", "📦 Order Lookup", "📝 Ticket Draft"])

with policy_tab:
    st.subheader("Ask a policy question")
    question = st.text_input("Your question", placeholder="How long does standard delivery take?")
    if st.button("Find policy answer", key="policy"):
        result = answer_policy(question)
        st.write(result["answer"])
        if result["source"]:
            st.caption(f"Source: {result['source']}")
        else:
            st.info("No policy citation available. Escalate to a human agent.")

with order_tab:
    st.subheader("Read-only order lookup")
    order_id = st.text_input("Order ID", placeholder="ORD-1007")
    if st.button("Look up order", key="order"):
        row = lookup_order(order_id)
        if row:
            st.success("Matching synthetic order found.")
            st.table(row)
        else:
            st.error("Order not found. Check the order ID.")
    st.caption("This feature only reads data/orders.csv; it cannot edit an order.")

with ticket_tab:
    st.subheader("Prepare a support-ticket draft")
    with st.form("ticket_form"):
        t_order = st.text_input("Order ID (optional)")
        t_name = st.text_input("Customer name")
        category = st.selectbox("Issue category", ["Delivery", "Return enquiry", "Warranty", "Product question", "General enquiry"])
        message = st.text_area("Customer message")
        response = st.text_area("Suggested response")
        submitted = st.form_submit_button("Create draft")
    if submitted:
        st.session_state.ticket = create_ticket_draft(t_order, t_name, category, message, response)
    if "ticket" in st.session_state:
        ticket = st.session_state.ticket
        st.json(ticket)
        approval = st.checkbox("I have reviewed this draft and explicitly approve it (session only).")
        if st.button("Apply approval decision"):
            st.session_state.ticket = approve_ticket(ticket, approval)
            st.success(st.session_state.ticket["status"])
        st.info("Approval here is a demonstration only. Nothing is sent, saved to a ticketing system, or communicated to a customer.")
