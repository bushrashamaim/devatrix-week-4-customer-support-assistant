# Project Scope — Customer Support & Operations Assistant

## Problem
Support agents at a fictional small online retailer repeatedly search policy documents and order records before replying to customers. This manual process can be slow and inconsistent.

## Goal
Build a small prototype that helps an internal support agent find policy guidance, inspect an order record, and prepare a ticket draft while keeping consequential actions under human control.

## In-scope features
1. **Policy answers with citations:** retrieve relevant passages from the four supplied policy documents and show the source filename.
2. **Read-only order lookup:** search the synthetic order dataset by order ID and display the matching record without changing it.
3. **Ticket drafting with explicit approval:** create a draft from entered details; require a human approval checkbox before marking it approved in the current app session.

## Non-goals
- No refunds, payments, return authorization, cancellations, or order edits.
- No sending email, SMS, WhatsApp, or tickets to an external service.
- No real customer data, authentication, or production deployment.
- No autonomous decisions about warranty or return eligibility.

## Users
Primary: internal customer-support agent. Secondary: support supervisor reviewing drafts.

## Success measures
- Policy response includes a relevant source citation.
- Unknown policy questions are declined rather than fabricated.
- Order lookup returns the correct synthetic record and does not modify it.
- Ticket remains a draft until explicit human approval.
- A basic demo can be completed locally in under five minutes.

## Constraints and risks
Use free local tools and synthetic data only. Keyword matching can miss paraphrases; a human must verify policy answers. Mentor must review and approve scope and sample data.
