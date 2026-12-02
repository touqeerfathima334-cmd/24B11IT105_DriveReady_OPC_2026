# Day 8 – An AI Workforce with a Supervisor

## Overview

On Day 8 of the DriveReady AI Agents – One Person Company (OPC) training program, I learned how to build an AI workforce using multiple specialized agents managed by a supervisor.

The supervisor decides which agent should handle a request and coordinates the workflow until the task is completed.

## Concepts Learned

- Multi-Agent Systems
- Supervisor Agent
- Sales and Marketing Agents
- Owner Approval using Human-in-the-Loop
- Operations Agent
- Decline Agent
- LangGraph StateGraph
- Conditional Routing
- Workflow Management

## Project Description

This project implements an AI-powered customer support and order management system for **Sweet Crumbs Home Bakery**.

The system uses multiple agents to handle customer enquiries, process bakery orders, generate marketing posts, and request owner approval before confirming orders.

## Agents Used

1. **Supervisor Agent** – Understands the request and assigns work to the appropriate agent.
2. **Sales Agent** – Handles customer enquiries, checks prices and collects order details.
3. **Marketing Agent** – Creates Instagram promotional posts.
4. **Owner Approval Agent** – Requests the owner's approval before processing an order.
5. **Operations Agent** – Saves approved orders and generates invoices.
6. **Decline Agent** – Handles orders rejected by the owner.

## Project Workflow

1. Customer or owner enters a message.
2. The supervisor identifies the type of request.
3. The appropriate agent handles the request.
4. For complete orders, the owner is asked for approval.
5. If approved, the operations agent saves the order and generates an invoice.
6. If rejected, the decline agent sends a rejection message.
7. The supervisor finishes the workflow.

## Technologies Used

- Python
- LangChain
- LangGraph
- Groq API
- Pydantic

## Files Included

- `app.py` – Main application.
- `agents.py` – Contains specialized agent functions.
- `team.py` – Defines the supervisor and multi-agent workflow.
- `tools.py` – Contains tools used by the agents.
- `graph.py` – Graph-related implementation.
- `order_model.py` – Order data model.
- `requirements.txt` – Project dependencies.

## Testing Results

The following tests were successfully completed:

- Checked cupcake price – Rs 80.
- Placed an order for two eggless chocolate cakes.
- Tested owner approval and invoice generation – Rs 1300.
- Tested owner rejection of an order.
- Generated an Instagram promotional post for chocolate cupcakes.

All four main test scenarios worked successfully.

## How to Run

1. Activate the Python virtual environment.
2. Install the required dependencies using:

   `pip install -r requirements.txt`

3. Configure the Groq API key in the `.env` file.
4. Run the application:

   `python app.py`

## Learning Outcome

Through this task, I learned how multiple specialized AI agents can work together under a supervisor. I also understood how LangGraph manages workflows, conditional routing, human approval, and task execution in an AI-powered business application.
