# Day 7 – AI Agent with Human Approval (LangGraph)

## Project Overview
This project implements a bakery cake-ordering AI agent using LangGraph, Python, and structured output with Pydantic. The agent collects customer order details, calculates the total price, and waits for the owner's approval before confirming the order.

## Features
- Collects customer name, cake type, quantity, pickup date and eggless preference.
- Uses Pydantic for structured order data.
- Calculates the order total using the bakery menu.
- Uses LangGraph's `interrupt()` to pause and request owner approval.
- Confirms the order only after approval.
- Declines the order if the owner rejects it.
- Saves approved orders to a CSV file.

## Agents
- **Sales Agent:** Collects and structures the customer order.
- **Owner Approval:** Waits for the owner to approve or reject the order.
- **Operations:** Saves and confirms the order after approval.

## Technologies Used
- Python
- LangGraph
- LangChain
- Pydantic
- CSV

## Testing
- Tested order confirmation after owner approval (YES).
- Tested order rejection (NO).
- Tested saving orders after approval.
- Experimented with saving an order before approval and observed that rejected orders could be saved incorrectly.

## Learning Outcome
Learned how to build a multi-step AI agent workflow, use structured data with Pydantic, implement human-in-the-loop approval using LangGraph interrupts, and control when an order is saved.

This project was completed as part of the DriveReady AI Agents – One Person Company (OPC) training program.
