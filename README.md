# AI Customer Support System

## Project Description
The AI Customer Support System demonstrates three agentic workflow patterns to process and analyze customer queries. It helps identify customer issues, direct queries to the appropriate support team, and analyze customer complaints.

## Workflow Patterns Implemented

### 1. Prompt Chaining
Identifies the customer's issue and generates a suitable predefined solution based on the identified category.

### 2. Routing
Classifies customer queries and directs them to the appropriate support team, such as Billing, Technical, or General Support.

### 3. Parallelization
Analyzes customer complaints simultaneously using three tasks:
- Urgency Detection
- Sentiment Analysis
- Complaint Summarization

## Technologies Used
- Python
- Streamlit
- ThreadPoolExecutor
- Visual Studio Code

## Project Structure
```text
AI-Customer-Support/
│
├── app.py
├── prompt_chaining.py
├── routing.py
├── parallelization.py
├── requirements.txt
└── README.md
```

## Installation and Execution

1. Clone or download this repository.
2. Install the required package:

```bash
pip install -r requirements.txt
```

3. Run the application:

```bash
python -m streamlit run app.py
```

## Note
This project demonstrates workflow patterns using rule-based Python logic. It does not currently connect to an external Large Language Model (LLM) or AI API.