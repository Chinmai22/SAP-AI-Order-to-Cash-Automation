# SAP AI Order-to-Cash Automation Simulator

🚀 **Building an AI-powered SAP SD Order-to-Cash Automation Simulator using Python, SQL, and Generative AI.**

## 📌 Project Overview

This project aims to simulate SAP Sales and Distribution (SAP SD) Order-to-Cash processes and enhance sales order management through Artificial Intelligence.

The goal is to develop an AI-powered assistant that can understand customer and sales order information, retrieve relevant business data, and answer questions using natural language.

The project combines SAP SD functional knowledge with Python programming, database management, backend development, and Generative AI.

## 🎯 Project Objectives

- Simulate the SAP SD Order-to-Cash business process.
- Manage customer and material master data.
- Create and manage sales orders.
- Track ordered, delivered, and pending quantities.
- Monitor delivery, billing, and payment statuses.
- Integrate an AI assistant to answer sales order-related questions.
- Generate customer summaries and sales order insights using actual database information.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application and backend development |
| SQLite | Database management |
| SQL | Data retrieval and analysis |
| Generative AI / LLM | AI-powered business assistant |
| Streamlit | Planned user interface |
| FastAPI | Planned backend API |

## 📂 Project Structure

```text
SAP_AI_Order_To_Cash/
│
├── Database/
│   ├── create_sales_order.py
│   ├── db_setup.py
│   ├── insert_data.py
│   └── view_data.py
│
├── docs/
│   └── sales-order-process.md
│
├── main.py
├── README.md
└── .gitignore
```

## ⚙️ Current Implementation

The initial development phase includes:

- [x] Python development environment setup.
- [x] SQLite database creation.
- [x] Customer master data creation.
- [x] Material master data creation.
- [x] Inserting customer and material records.
- [x] Retrieving database records.
- [x] Initial sales order creation functionality.
- [ ] Enhanced sales order validations.
- [ ] Delivery quantity tracking.
- [ ] Billing and payment tracking.
- [ ] AI assistant integration.
- [ ] Natural-language sales order queries.
- [ ] Interactive application dashboard.

## 🤖 Planned AI Capabilities

The AI assistant is intended to answer business questions such as:

1. How many sales orders has a customer placed?
2. What is the total quantity ordered by a customer?
3. How many units have been delivered?
4. How many units are pending delivery?
5. What is the total value of a customer's orders?
6. Which sales orders are delayed?
7. What is the current status of a particular sales order?
8. Which customers have the highest order value?

AI-generated responses will be grounded in information retrieved from the project database.

## 📚 Learning Approach

This project is being developed step by step, with a focus on understanding both the technical implementation and the underlying SAP SD business processes.

The development journey covers:

- SAP SD Order-to-Cash fundamentals.
- Python programming.
- SQL and database management.
- Backend development.
- Generative AI and LLM integration.
- Business data analysis.

## 🚧 Project Status

**Currently in development.**

The initial database foundation and sales order creation functionality are being developed. AI integration and the interactive application will be introduced in subsequent phases.

---

**Author:** Chinmai Deepika Murugan

*Learning, building, and exploring the possibilities of AI in enterprise business processes.*
