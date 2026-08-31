# Autonomous LLM Reliability & Self-Healing Agent

An AI-powered LLMOps and reliability monitoring platform designed to evaluate LLM responses, detect low-quality or potentially hallucinated outputs, and automatically improve prompts through a self-healing workflow.

The project uses a multi-agent architecture with LangGraph, local LLM inference through Ollama, persistent monitoring with SQLite, structured validation using Pydantic, LLM evaluation using DeepEval, and an interactive Streamlit dashboard.

---

## Project Overview

Large Language Models can produce responses that are inaccurate, irrelevant, inconsistent, or potentially hallucinated. This project aims to build an automated reliability layer around an LLM.

The system:

1. Accepts and validates user prompts.
2. Sends prompts to a local LLM.
3. Records prompts, responses, latency, and evaluation metrics.
4. Evaluates response quality.
5. Detects poor-performing responses.
6. Automatically improves problematic prompts.
7. Retries the LLM with the improved prompt.
8. Compares the original and improved results.
9. Stores the complete execution history.
10. Displays system performance through a monitoring dashboard.

---

## System Architecture

                         User Prompt
                              |
                              v
                    +-------------------+
                    |    Input Agent    |
                    |    Validation     |
                    +---------+---------+
                              |
                              v
                    +-------------------+
                    |   Logging Agent   |
                    |  Prompt Tracking  |
                    +---------+---------+
                              |
                              v
                    +-------------------+
                    |     LLM Agent     |
                    |      Ollama       |
                    +---------+---------+
                              |
                              v
                    +-------------------+
                    |  Evaluator Agent  |
                    |  Quality Analysis |
                    +---------+---------+
                              |
                         +----+----+
                         |         |
                       PASS       FAIL
                         |         |
                         v         v
                    +--------+  +-------------------+
                    |  Save  |  | Self-Healing      |
                    | Result |  | Agent             |
                    +----+---+  +---------+---------+
                         |                |
                         |                v
                         |        Improved Prompt
                         |                |
                         |                v
                         |           LLM Retry
                         |                |
                         |                v
                         |           Evaluation
                         |                |
                         +-------+--------+
                                 |
                                 v
                          SQLite Database
                                 |
                                 v
                         Streamlit Dashboard

---

## Multi-Agent Workflow

### 1. Input Agent

The Input Agent is responsible for validating incoming user prompts.

Responsibilities:

- Prompt validation
- Empty input detection
- Input cleaning
- Structured data generation
- Input consistency using Pydantic

---

### 2. Logging Agent

The Logging Agent maintains a record of LLM interactions.

It tracks:

- User prompt
- Timestamp
- Session information
- Model information
- Execution details
- Response latency

---

### 3. LLM Agent

The LLM Agent connects the workflow to a locally hosted Large Language Model using Ollama.

Responsibilities:

- Execute prompts
- Generate responses
- Measure response latency
- Track model information
- Return structured LLM output

---

### 4. Evaluator Agent

The Evaluator Agent evaluates the quality and reliability of generated responses.

Evaluation metrics can include:

- Faithfulness
- Answer relevancy
- Response quality
- Overall evaluation score
- Response latency

DeepEval is used to support automated LLM evaluation.

---

### 5. Self-Healing Agent

The Self-Healing Agent is responsible for recovering from poor-quality LLM responses.

If an evaluation score falls below the configured threshold, the agent analyzes the failed interaction and generates an improved prompt.

Example:

Original Prompt:

"Tell me about AI"

        |
        v

Evaluation

Low Quality

        |
        v

Self-Healing Agent

        |
        v

Improved Prompt:

"Explain Artificial Intelligence in simple terms,
including its applications and real-world examples."

        |
        v

LLM Retry

        |
        v

Re-Evaluation

The system stores both attempts and compares their evaluation scores to measure improvement.

---

## Observability

The platform maintains an execution history to monitor LLM performance.

The system tracks:

| Metric | Description |
|--------|-------------|
| Prompt | User input |
| Response | Generated LLM output |
| Latency | Response generation time |
| Model | LLM used |
| Evaluation Score | Response quality |
| Status | Pass / Fail |
| Retry Count | Number of recovery attempts |
| Improved Prompt | Self-healed prompt |
| Timestamp | Time of execution |

---

## Database

SQLite is used for lightweight persistent storage.

The project contains the following logical tables:

### prompts

- id
- prompt
- timestamp

### responses

- id
- prompt_id
- response
- latency
- model

### evaluations

- id
- response_id
- score
- status
- reason

### retry_history

- id
- old_prompt
- new_prompt
- old_score
- new_score
- retry_count

---

## Streamlit Dashboard

The project includes an interactive monitoring dashboard for visualizing LLM reliability and performance.

The dashboard can display:

- Total prompts processed
- Average response latency
- Average evaluation score
- Pass/fail ratio
- Evaluation score trends
- Response latency trends
- Retry success rate
- Recent LLM interactions
- Failed prompts
- Prompt improvement history

---

## Technology Stack

| Technology | Purpose |
|------------|---------|
| Python | Core development |
| LangGraph | Multi-agent workflow orchestration |
| LangChain | LLM application framework |
| Ollama | Local LLM inference |
| Pydantic | Data validation |
| SQLite | Persistent storage |
| SQLAlchemy | Database interaction |
| DeepEval | LLM evaluation |
| Streamlit | Monitoring dashboard |
| Plotly | Data visualization |
| Pandas | Data processing |
| python-dotenv | Environment configuration |

---

## Project Structure

LLMOps-Agent/
|
+-- agents/
|   +-- input_agent.py
|   +-- llm_agent.py
|   +-- evaluator_agent.py
|   +-- self_healing_agent.py
|   +-- logging_agent.py
|
+-- database/
|   +-- db.py
|   +-- models.py
|
+-- graph/
|   +-- workflow.py
|
+-- dashboard/
|   +-- dashboard.py
|
+-- utils/
|   +-- helpers.py
|
+-- prompts/
|
+-- main.py
+-- requirements.txt
+-- .env
+-- README.md

---

## Installation

### 1. Clone the Repository

git clone <your-repository-url>

cd LLMOps-Agent

---

### 2. Create a Virtual Environment

python -m venv myenv

Activate the environment:

Mac/Linux:

source myenv/bin/activate

Windows:

myenv\Scripts\activate

---

### 3. Install Python Dependencies

pip install -r requirements.txt

---

### 4. Install Ollama

Install Ollama for your operating system.

Verify the installation:

ollama --version

Check installed models:

ollama list

Pull the required model:

ollama pull llama3

Test the model:

ollama run llama3

---

## Running the Project

Start the main application:

python main.py

Run the Streamlit dashboard:

streamlit run dashboard/dashboard.py

The Streamlit application will provide a local URL that can be opened in a browser.

---

## Example Workflow

User Prompt:

"Explain machine learning"

        |
        v

Input Validation

        |
        v

Prompt Logged

        |
        v

Ollama LLM

        |
        v

Response Generated

        |
        v

Evaluation

        |
        v

Quality Score

        |
        v

PASS

        |
        v

Store Results

---

## Self-Healing Example

User Prompt:

"Tell me AI"

        |
        v

LLM Response

        |
        v

Evaluation

        |
        v

Low Evaluation Score

        |
        v

Self-Healing Agent

        |
        v

Improved Prompt

        |
        v

LLM Retry

        |
        v

Re-Evaluation

        |
        v

Compare Scores

        |
        v

Store Retry History

---

## Project Objectives

- Build a practical LLMOps monitoring system.
- Implement multi-agent orchestration using LangGraph.
- Monitor LLM response quality and performance.
- Detect unreliable responses.
- Implement automated prompt optimization.
- Create a self-healing LLM workflow.
- Maintain persistent evaluation history.
- Visualize LLM performance through a dashboard.
- Demonstrate an end-to-end AI reliability pipeline.

---

## Future Improvements

- Add distributed tracing with OpenTelemetry.
- Add support for multiple LLM providers.
- Implement advanced hallucination detection.
- Add RAG-based evaluation.
- Add authentication and role-based access control.
- Add configurable evaluation thresholds.
- Add experiment tracking.
- Add automated model comparison.
- Add production deployment using Docker.
- Add cloud database support.
- Implement continuous evaluation pipelines.
- Add model performance benchmarking.
- Add alerting for repeated LLM failures.

---

## Project Status

Currently under development.

Development milestones:

- [x] Project setup
- [x] Python dependencies
- [ ] Input Agent
- [ ] Database Layer
- [ ] Logging Agent
- [ ] LLM Agent
- [ ] Evaluator Agent
- [ ] Self-Healing Agent
- [ ] LangGraph Workflow
- [ ] Streamlit Dashboard
- [ ] End-to-End Testing
- [ ] Documentation and Demo

---

## Learning Outcomes

This project provides practical experience with:

- Large Language Models
- LLMOps
- Multi-Agent Systems
- LangGraph
- LangChain
- Prompt Engineering
- Automated LLM Evaluation
- Hallucination Detection
- Self-Healing AI Systems
- Local LLM Deployment
- Database Logging
- AI Observability
- Data Visualization

---

## Author

Dhanush K

Interested in AI Engineering, LLMOps, Multi-Agent Systems, Software Development, and Intelligent Automation.

---

## License

This project is intended for educational and portfolio purposes.
