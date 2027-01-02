"""Source for my six CVs (Forward Deployed Engineer, AI Engineer, Data Scientist, Data Engineer, AI Automation Engineer, AI Agent Manager).

Writes one HTML file per CV into the given folder; print each to PDF with Edge or Chrome, e.g.
    python cv/build_cv.py cv
    msedge --headless=new --no-pdf-header-footer --print-to-pdf=ai-engineer/Eshaa_Venkatesh_CV_AI_Engineer.pdf cv/Eshaa_Venkatesh_CV_AI_Engineer.html
Each CV must stay at two A4 pages.
"""

import html
import sys
from pathlib import Path

OUT = Path(sys.argv[1])

CONTACT = (
    'Munich, Germany | Open to relocation | +49 15219446911 | '
    '<a href="mailto:eshaavenkatesh3@gmail.com">eshaavenkatesh3@gmail.com</a>',
    '<a href="https://linkedin.com/in/eshaa-venkatesh-90bbb71b7">linkedin.com/in/eshaa-venkatesh-90bbb71b7</a> | '
    '<a href="https://github.com/Esha-ctrl">github.com/Esha-ctrl</a> | Available from February 2027',
)
EDUCATION = [
    ("HSB Hochschule Bremen – International Graduate Center | Bremen, Germany",
     "MBA, Business Management & Digital Transformation (grade 1.4) | Expected February 2027"),
    ("BMS College of Engineering | Bangalore, India",
     "B.E. Electronics (grade 1.43), focus on Python, ML and Deep Learning | Aug 2018 – Aug 2022"),
]
LANGUAGES = "English (C2), German (B1, actively improving), Hindi, Tamil, Kannada (C2)"
CAPMONT = ("CAPMONT GERMANY GMBH | Munich, Germany | March 2026 – Present",
           "AI & IT Engineer (Working Student Mar – Sep 2026, Intern since Oct 2026)")
BY = "BLUE YONDER (supply chain software) | Bangalore, India | Jan 2022 – Oct 2024"

RESOLVER = ("Supply Chain Exception Resolver",
            "LangGraph, MCP, Odoo, FastAPI, React/TypeScript, PostgreSQL, Langfuse", [
    "AI agents investigate simulated supply chain exceptions (late shipments, stock mismatches, customer order changes) in a real Odoo ERP through read-only MCP tools and propose typed fixes; a deterministic policy engine and single-use approval tokens decide what runs, and everything else waits for a person in a React approval UI, with a full audit trail.",
    "On 120 held-out simulated cases: 98.3% correct actions at EUR 0.013 per case and 0 unsafe executions across 40 prompt-injection attacks; a supervisor-plus-specialists design was measured against a single agent and did not beat it, so the single agent stays.",
])
SEARCH_B1 = "Product search over 150K Amazon products: keyword and vector retrieval in one PostgreSQL database, rank fusion and LightGBM learning to rank; timeouts, circuit breakers and fallbacks at every stage, and a zero-downtime embedding model swap."
SEARCH_STACK = "PostgreSQL (BM25 + pgvector), LightGBM, PyTorch, ONNX Runtime, FastAPI, MLflow, OpenTelemetry"
SEARCH_TITLE = "Resilient Product Search – Hybrid Retrieval & Learning to Rank"
SEARCH_DOT = (SEARCH_TITLE, SEARCH_STACK, [SEARCH_B1,
    "On 2,000 held-out queries: NDCG@10 6% above the BM25 baseline and recall@100 73% vs 62%, at 212 ms p95 latency. Every addition had to beat its predecessor with a bootstrap confidence interval; a cross-encoder reranker was rejected for lower quality and doubled latency."])
SEARCH_SEMI = (SEARCH_TITLE, SEARCH_STACK, [SEARCH_B1,
    "On 2,000 held-out queries: NDCG@10 6% above the BM25 baseline and recall@100 73% vs 62%, at 212 ms p95 latency; every addition had to beat its predecessor with a bootstrap confidence interval; a cross-encoder reranker was rejected for lower quality and doubled latency."])
SCALESIGHT = ("ScaleSight – Where AI-Built Web Apps Break Under Load",
              "Python, tree-sitter, Docker, PostgreSQL, Locust, Claude API, Streamlit", [
    "Reads an AI-built Node.js app, predicts which endpoint breaks first under load and why, explains each problem with Claude and checks every prediction with a stepped load test on a local Docker copy; rule-based analysers and a capacity model decide, the LLM only explains.",
    "On 7 open-source apps: all 27 endpoints broke within 2× of the predicted load; an LLM reading the code found more of 84 labelled problems than my rules (62% vs 24%), and only 8 of 37 suggested fixes were safe as written.",
])

TWM_TITLE = "Tool-Outcome World Model for LLM Agents"
TWM = (TWM_TITLE, "PyTorch, PEFT/TRL, Qwen2.5 LoRA, Claude API", [
    "Tested whether predicting a tool call's outcome makes an LLM agent safer, on 400 seeded server tasks with traps: rules vs. a from-scratch transformer, prompted and LoRA-tuned Qwen, and an oracle.",
    "Reliable harm prediction cut unsafe actions from 15% to 0% and raised success by 14 points (p < 10<sup>−8</sup>); a model more accurate on the next state was no safer, as it caught only half of the harmful actions.",
])

AI_EVAL = "offline and online LLM evaluation, LLM-as-a-judge, hallucination and groundedness checks, guardrails, prompt-injection testing, A/B testing, Arize Phoenix, Langfuse, OpenTelemetry"
RAG = "retrieval-augmented generation, hybrid search and reranking, embeddings, vector databases (pgvector, Qdrant), document intelligence (Docling, Azure Document Intelligence), multilingual text"
FT = "PyTorch, Hugging Face (Transformers, PEFT, TRL), LoRA/QLoRA, DPO, distillation, quantisation, vLLM, scikit-learn, TensorFlow"
DD_1 = "Built and owned Data Doctor, an automated resolution system in Python that ran within scheduled job windows, tracked every record through staging, ingestion, validation and downstream hand-off, and identified which records failed, where and why."
DD_2 = "Designed its automatic reprocessing of recoverable errors across 100+ customer environments and surfaced the rest with their root cause, reducing data errors by 40%."
SCRIPTS = "Built Python, SQL and Bash automation scripts and API-based services for cross-platform data exchange; adopted as the team standard, saving 25+ hours of manual work per week."
AZURE = "Executed Azure cloud migration and deployment (35% fewer operational incidents, 50% better deployment efficiency); led root-cause analysis that cut recurring incidents by 18%."
ETL = "Maintained and optimised Control-M-orchestrated ETL pipelines on Azure for WMS and TMS systems processing 500K+ records daily, improving analytics performance by ~40%."
ASSIST = "Build LLM-powered assistants and agents (Claude, GPT, Gemini) that handle multi-turn conversations, detect user intent and execute actions through APIs, connected data sources and MCP servers, with hand-off to a person for cases the agent should not resolve alone."
RAGTOOLS = "Build RAG, document-intelligence and knowledge-search tools for investment and operational processes, using embeddings, vector search, prompt engineering and fine-tuning for accurate answers over multilingual and noisy inputs."
EVALS = "Design offline and online LLM evaluation (benchmark test suites, LLM-as-a-judge, hallucination and policy-compliance checks, response-safety guardrails) and run A/B tests on model and prompt variants before rollout."
FLASK = "Deployed and secured an internal Python/Flask app on Azure App Service with Entra ID single sign-on, group-based access control, automated backups and a disaster recovery plan."

CVS = {
    "forward-deployed-engineer/Eshaa_Venkatesh_CV_Forward_Deployed_Engineer.pdf": dict(
        role="Forward Deployed AI Engineer – LLM Agents, Enterprise Integrations & Production AI Systems",
        summary="AI engineer with nearly 4 years of experience taking AI and automation systems from customer discovery to production, in roles that sit between engineering and the people who use the system. At Capmont I scope use cases with business teams, then build and ship LLM agents with tool calling, MCP and human hand-off, RAG and document-intelligence tools, and the evaluations and guardrails that gate every rollout. At Blue Yonder I was the technical interface between 200+ enterprise customers and engineering on Azure, and built Data Doctor, a Python system that automatically resolved recoverable data failures across 100+ customer environments. Strong in Python, LangGraph, integrations and LLM evaluation; comfortable in front of customers, with messy data and systems, and owning the outcome after go-live.",
        skills=[
            ("LLMs and agents", "AI agents with tool calling, multi-agent systems, MCP servers, LangGraph, LangChain, LiteLLM, human-in-the-loop, intent detection, prompt engineering; OpenAI, Claude, Gemini, Azure AI, open models (Llama, Qwen)"),
            ("RAG and NLP", RAG), ("Fine-tuning and serving", FT), ("Evaluation and safety", AI_EVAL),
            ("Engineering and MLOps", "Python (FastAPI, Pydantic, Flask), TypeScript, React, REST APIs, SaaS API integrations, ERP integration (Odoo), microservices, Temporal, Docker, Kubernetes, CI/CD (GitHub Actions), pytest, Git; SQL, Bash, PostgreSQL, Databricks, Airflow, Control-M; Azure, AWS, Google Cloud"),
            ("Governance and ways of working", "customer discovery and use-case scoping, workshops and demos, runbooks and playbooks; EU AI Act, GDPR; Claude Code, Cursor, GitHub Copilot, code review"),
        ],
        capmont=[
            "Own AI projects end to end, from scoping use cases with business teams to production; drive company-wide AI adoption through workshops and demos that turn team workflows into agent use cases.",
            ASSIST, RAGTOOLS, EVALS,
            "Operationalise ML and AI models (OpenAI, Azure AI, Google Cloud ML) with production monitoring for quality, latency, cost and drift; build classification models with confidence thresholds that decide when a request is resolved automatically and when it goes to a human reviewer.",
            FLASK,
        ],
        by_role="ML & Automation Engineer – Technical Consultant, Cloud Solutions (progressed from intern)",
        by=[
            "Technical interface between 200+ enterprise customers and engineering in global Agile teams; worked with business, legal and IT teams on data usage and compliance, wrote AI-workflow playbooks and mentored 14 interns.",
            DD_1, DD_2, SCRIPTS, AZURE, ETL,
        ],
        projects=[RESOLVER, SEARCH_SEMI, TWM, SCALESIGHT],
    ),
    "ai-engineer/Eshaa_Venkatesh_CV_AI_Engineer.pdf": dict(
        role="AI Engineer – LLM Agents, RAG, Fine-Tuning & Production AI Systems",
        summary="AI engineer with nearly 4 years of experience building AI and automation systems and owning them in production. At Capmont I build LLM agents with tool calling, MCP and human hand-off, RAG and document-intelligence tools, and the evaluation and guardrails that gate every rollout. At Blue Yonder I built Data Doctor, a Python system that automatically resolved recoverable data failures across 100+ customer environments, and supported 200+ enterprise customers on Azure. Strong in Python, LangGraph, fine-tuning, model serving and LLM evaluation; comfortable taking a system from stakeholder discovery to deployment, monitoring and cost control.",
        skills=[
            ("LLMs and agents", "AI agents with tool calling, multi-agent systems, MCP, LangGraph, LangChain, LiteLLM, human-in-the-loop, intent detection; OpenAI, Claude, Gemini, Azure AI, open models (Llama, Qwen)"),
            ("RAG and NLP", RAG), ("Fine-tuning and serving", FT), ("Evaluation and safety", AI_EVAL),
            ("Engineering and MLOps", "Python (FastAPI, Pydantic, Flask), REST APIs, microservices, Temporal, Docker, Kubernetes, CI/CD (GitHub Actions), pytest, Git; SQL, Bash, PostgreSQL, Databricks, Airflow, Control-M; Azure, AWS, Google Cloud"),
            ("Governance and ways of working", "EU AI Act, GDPR; stakeholder discovery, Claude Code, Cursor, GitHub Copilot, code review"),
        ],
        capmont=[
            ASSIST, RAGTOOLS, EVALS,
            "Operationalise ML and AI models (OpenAI, Azure AI, Google Cloud ML) with production monitoring for quality, latency, cost and drift; maintain Python and SQL pipelines for training and evaluation.",
            "Own AI projects end to end and drive company-wide AI adoption; develop classification models with confidence thresholds that decide when a request is resolved automatically and when it goes to a human reviewer.",
            FLASK,
        ],
        by_role="ML & Automation Engineer – Technical Consultant, Cloud Solutions (progressed from intern)",
        by=[
            DD_1, DD_2, SCRIPTS, AZURE, ETL,
            "Supported 200+ enterprise customers as technical interface to engineering in global Agile teams; worked with business, legal and IT teams on data usage and compliance; wrote AI-workflow playbooks and mentored 14 interns.",
        ],
        projects=[RESOLVER, SEARCH_DOT, TWM, SCALESIGHT],
    ),
    "data-scientist/Eshaa_Venkatesh_CV_Data_Scientist.pdf": dict(
        role="Data Scientist – Machine Learning, Forecasting, Experimentation & LLM Evaluation",
        summary="Data scientist with nearly 4 years of experience turning business problems into machine learning and AI systems that run in production. At Capmont I build classification models with confidence thresholds, LLM assistants with RAG, and offline and online evaluation with A/B tests before every rollout. At Blue Yonder I worked with supply-chain data for 200+ enterprise customers, built Data Doctor, a Python system that automatically resolved recoverable data failures across 100+ customer environments, and optimised ETL pipelines processing 500K+ records daily. Strong in Python, SQL, statistics, forecasting and experiment design; used to explaining model decisions to non-technical stakeholders.",
        skills=[
            ("Programming and data", "Python (pandas, NumPy, SciPy, statsmodels, Pydantic, FastAPI), SQL, Bash, PostgreSQL, Databricks, PySpark, Snowflake, dbt, Apache Airflow, Control-M, ETL pipelines"),
            ("Machine learning", "classification and regression, gradient boosting (LightGBM, XGBoost), time-series and probabilistic forecasting, anomaly detection, scikit-learn, PyTorch, Hugging Face, SHAP and model explainability, optimisation (OR-Tools); research papers into reproducible code"),
            ("Statistics and experimentation", "A/B testing, experiment design, hypothesis testing, CUPED, causal inference, backtesting, decision systems with confidence thresholds"),
            ("GenAI and NLP", "LLMs (OpenAI, Claude, Gemini, Azure AI), RAG, embeddings, vector search, fine-tuning, text-to-SQL, document intelligence, multilingual and noisy text"),
            ("LLM evaluation", "offline and online evaluation, LLM-as-a-judge, hallucination and groundedness checks, benchmark test suites, Arize Phoenix"),
            ("MLOps", "MLflow, model deployment and monitoring (quality, latency, cost, drift), REST APIs, Docker, CI/CD, Git; Azure, AWS, Google Cloud"),
            ("Ways of working", "stakeholder discovery, explaining model decisions to non-technical audiences, Claude Code, Cursor, GitHub Copilot, code review"),
        ],
        capmont=[
            "Develop classification models and decision logic with confidence thresholds that decide when a request can be resolved automatically and when it goes to a human reviewer; explain model scores to business stakeholders.",
            "Design offline and online LLM evaluation (benchmark test suites, LLM-as-a-judge, hallucination and policy-compliance checks) and run A/B tests to compare model and prompt variants before rollout.",
            "Build RAG, document-intelligence and knowledge-search tools for investment and operational processes, using embeddings, vector search, prompt engineering and fine-tuning over multilingual and noisy inputs.",
            "Build LLM-powered assistants (Claude, GPT, Gemini) that handle multi-turn conversations, detect user intent and act through APIs and MCP servers, with hand-off to a person when needed.",
            "Operationalise ML and AI models (OpenAI, Azure AI, Google Cloud ML) with production monitoring for quality, latency, cost and drift; maintain Python and SQL pipelines for training and evaluation.",
            "Own AI projects end to end: analyse processes with stakeholders, translate them into technical designs, build prototypes and take applications live; drive company-wide AI adoption.",
        ],
        by_role="Data Scientist – Technical Consultant, Cloud Solutions (progressed from intern)",
        by=[
            "Built and owned Data Doctor, a Python system that tracked every record through staging, ingestion, validation and downstream hand-off, identified which records failed, where and why, and automatically reprocessed recoverable errors across 100+ customer environments, reducing data errors by 40%.",
            "Maintained and optimised ETL pipelines orchestrated with Control-M on Azure for warehouse (WMS) and transportation (TMS) systems processing 500K+ records daily, improving analytics performance by ~40%.",
            "Led root-cause analysis that cut recurring incidents by 18%; executed Azure cloud migration and deployment (35% fewer operational incidents, 50% better deployment efficiency).",
            SCRIPTS,
            "Supported 200+ enterprise customers, including multi-site retail chains, as the technical interface between clients, business stakeholders and engineering in global Agile teams.",
            "Worked with business, legal and IT teams on data usage and compliance; ran demos, wrote playbooks on AI workflows, risks and impact, and mentored 14 interns.",
        ],
        projects=[SEARCH_DOT, TWM, SCALESIGHT, RESOLVER],
    ),
    "data-engineer/Eshaa_Venkatesh_CV_Data_Engineer.pdf": dict(
        role="Data Engineer – Data Pipelines, Lakehouse, Streaming & Data Quality",
        summary="Data engineer with nearly 4 years of experience building and running data pipelines and the automation around them. At Blue Yonder I maintained and optimised ETL pipelines for warehouse and transportation systems processing 500K+ records daily (~40% faster analytics), built Data Doctor, a Python system that tracked every record through staging, ingestion and validation and automatically reprocessed recoverable failures across 100+ customer environments, and executed an Azure cloud migration. At Capmont I build the Python and SQL pipelines and integrations behind ML and LLM systems in production. Strong in Python, SQL, Airflow, Spark, dbt and cloud data platforms.",
        skills=[
            ("Languages", "Python (pandas, PySpark, Pydantic, FastAPI), SQL, Bash"),
            ("Data platforms and storage", "Databricks, Delta Lake, Apache Iceberg, Snowflake, PostgreSQL, DuckDB; data modelling (star schema, medallion architecture)"),
            ("Pipelines and orchestration", "ETL/ELT, Apache Airflow, Control-M, Dagster, dbt, Apache Kafka, Spark Structured Streaming, batch and streaming processing, n8n"),
            ("Data quality and governance", "Great Expectations, dbt tests, data contracts, OpenLineage, data observability, root-cause analysis, GDPR"),
            ("Cloud and DevOps", "Azure, AWS, Google Cloud, Terraform, Docker, Kubernetes, CI/CD (GitHub Actions), Git, pytest, REST APIs"),
            ("AI for data", "LLM agents for root-cause analysis, text-to-SQL, document extraction, RAG, embeddings, vector search, MLflow"),
            ("Ways of working", "stakeholder discovery, global Agile teams, documentation and playbooks, Claude Code, Cursor, code review"),
        ],
        capmont=[
            "Maintain Python and SQL pipelines for model training and evaluation, and integrate APIs, databases and connected data sources into AI applications through MCP servers.",
            "Build document-intelligence and knowledge-search pipelines that ingest multilingual, noisy documents for investment and operational processes, with embeddings and vector search.",
            "Operationalise ML and AI models (OpenAI, Azure AI, Google Cloud ML) with production monitoring for quality, latency, cost and drift.",
            FLASK,
            "Own data and AI projects end to end: analyse processes with stakeholders, translate them into technical designs, build prototypes and take production-ready applications live.",
            "Build LLM agents and classification logic with confidence thresholds that automate requests and hand uncertain cases to a human reviewer.",
        ],
        by_role="Data Engineer – Technical Consultant, Cloud Solutions (progressed from intern)",
        by=[
            "Maintained and optimised ETL pipelines orchestrated with Control-M on Azure for warehouse (WMS) and transportation (TMS) systems processing 500K+ records daily, improving analytics performance by ~40%.",
            "Built and owned Data Doctor, a Python data-quality system that ran within scheduled job windows, tracked every record through staging, ingestion, validation and hand-off to downstream applications, and identified which records failed, where and why.",
            "Designed its automatic reprocessing of recoverable errors (duplicates, delimiter issues) across 100+ customer environments, surfacing the remaining failures with their root cause and reducing data errors by 40%.",
            AZURE, SCRIPTS,
            "Supported 200+ enterprise customers with installation, configuration and escalations; worked with business, legal and IT teams on data usage and compliance; onboarded and mentored 14 interns.",
        ],
        projects=[RESOLVER, SEARCH_DOT, TWM, SCALESIGHT],
    ),
    "ai-automation-engineer/Eshaa_Venkatesh_CV_AI_Automation_Engineer.pdf": dict(
        role="AI Process Automation Engineer – LLM Agents, Document Processing & Workflows",
        summary="AI automation engineer with nearly 4 years of experience turning manual business processes into reliable automated workflows. At Capmont I analyse processes with stakeholders and automate them with LLM agents that act through APIs and MCP servers, document-intelligence tools and human-in-the-loop review, and drive company-wide AI adoption. At Blue Yonder I built Data Doctor, an automated resolution system that reprocessed recoverable data failures across 100+ customer environments, and Python and SQL automation tools that became the team's standard and saved 25+ hours of manual work per week. Strong in Python, n8n, Airflow, LangGraph and API integration.",
        skills=[
            ("Process and workflow automation", "process analysis and redesign, n8n, Apache Airflow, Control-M, Temporal, REST and webhook integrations, ERP integration (Odoo), event-driven workflows"),
            ("AI agents", "LLM agents with tool calling, multi-agent systems, MCP, LangGraph, LangChain, human-in-the-loop approval, intent detection; OpenAI, Claude, Gemini, Azure AI"),
            ("Intelligent document processing", "OCR and layout-aware extraction (Docling, Azure Document Intelligence), classification with confidence thresholds, RAG, embeddings, German/English documents"),
            ("Engineering", "Python (FastAPI, Pydantic, Flask, pandas), SQL, Bash, PostgreSQL, Docker, Kubernetes, CI/CD, pytest, Git; Azure, AWS, Google Cloud"),
            ("Reliability and governance", "retries, idempotency, audit trails, monitoring (quality, latency, cost), LLM evaluation and guardrails, Arize Phoenix, GDPR, EU AI Act"),
            ("Ways of working", "stakeholder discovery, requirements to technical design, AI adoption and enablement, playbooks and demos, Claude Code, Cursor, GitHub Copilot"),
        ],
        capmont=[
            "Own AI and automation projects end to end and drive company-wide AI adoption: analyse processes with stakeholders, translate them into technical designs, build prototypes and take production-ready automations live.",
            "Build LLM-powered agents (Claude, GPT, Gemini) that detect user intent and execute actions through APIs, connected data sources and MCP servers, with hand-off to a person for cases the agent should not resolve alone.",
            "Automate document-heavy investment and operational processes with RAG, document-intelligence and knowledge-search tools that handle multilingual and noisy inputs.",
            "Develop classification models and decision logic with confidence thresholds that decide when a request is processed automatically and when it goes to a human reviewer.",
            "Design evaluation and response-safety guardrails for automations (test suites, LLM-as-a-judge, policy checks) and run A/B tests before rollout; monitor quality, latency, cost and drift in production.",
            FLASK,
        ],
        by_role="Automation Engineer – Technical Consultant, Cloud Solutions (progressed from intern)",
        by=[
            DD_1,
            "Designed its automatic reprocessing of recoverable errors (duplicates, delimiter issues) across 100+ customer environments, surfacing the remaining failures with their root cause and reducing data errors by 40%.",
            SCRIPTS, AZURE, ETL,
            "Supported 200+ enterprise customers as technical interface between clients, business and engineering; worked with legal and IT on data usage and compliance; ran demos, wrote AI-workflow playbooks and mentored 14 interns.",
        ],
        projects=[RESOLVER, SEARCH_DOT, TWM, SCALESIGHT],
    ),
    "ai-agent-manager/Eshaa_Venkatesh_CV_AI_Agent_Manager.pdf": dict(
        role="AI Agent Manager – Agent Workflows, Evaluation, Guardrails & Adoption",
        summary="AI automation engineer with nearly 4 years of experience turning manual processes into reliable automated workflows, now focused on building and running AI agents. At Capmont I find use cases with departments and ship LLM agents that act through APIs and MCP servers, with evaluations, guardrails and a person in the loop for cases the agent should not decide alone, and I drive company-wide AI adoption. In my own projects I measure whether agents can be trusted: 0 unsafe actions across 40 prompt-injection attacks, and unsafe actions cut from 15% to 0% with reliable harm prediction. At Blue Yonder I built Data Doctor, which automatically reprocessed recoverable data failures across 100+ customer environments, and automation tools that saved 25+ hours of manual work per week. I work with Claude Code every day.",
        skills=[
            ("AI agents", "LLM agents with tool calling, multi-agent systems (supervisor and specialists), MCP servers and connectors, LangGraph, LangChain, human-in-the-loop approval, intent detection; Claude, OpenAI, Gemini, Azure AI"),
            ("Agent evaluation and safety", "held-out eval sets, LLM-as-a-judge, prompt-injection testing, policy engines and single-use approval tokens, least-privilege tool access, audit trails, Langfuse, Arize Phoenix"),
            ("Coding agents", "Claude Code, Cursor, GitHub Copilot; reviewing agent-written code with tests, CI checks and code review"),
            ("Workflow automation", "process analysis and redesign, n8n, Apache Airflow, Control-M, Temporal, REST and webhook integrations, ERP integration (Odoo), document processing (Docling, Azure Document Intelligence)"),
            ("Engineering", "Python (FastAPI, Pydantic, Flask, pandas), SQL, TypeScript/React, PostgreSQL, Docker, CI/CD (GitHub Actions), pytest, Git; Azure, AWS, Google Cloud"),
            ("Governance and ways of working", "GDPR, EU AI Act; stakeholder discovery, use-case prioritisation, measuring impact (hours saved, adoption), AI enablement, playbooks and demos"),
        ],
        capmont=[
            "Build LLM-powered agents (Claude, GPT, Gemini) that detect user intent and execute actions through APIs, connected data sources and MCP servers, with hand-off to a person for cases the agent should not resolve alone.",
            "Own AI and automation projects end to end and drive company-wide AI adoption: discover use cases with departments, translate them into technical designs, build prototypes and take production-ready agents and automations live.",
            "Design evaluation and response-safety guardrails for agents (test suites, LLM-as-a-judge, policy checks) and run A/B tests before rollout; monitor quality, latency, cost and drift in production.",
            "Develop classification models and decision logic with confidence thresholds that decide when a request is processed automatically and when it goes to a human reviewer.",
            "Automate document-heavy investment and operational processes with RAG, document-intelligence and knowledge-search tools that handle multilingual and noisy inputs.",
            FLASK,
        ],
        by_role="Automation Engineer – Technical Consultant, Cloud Solutions (progressed from intern)",
        by=[
            DD_1,
            "Designed its automatic reprocessing of recoverable errors (duplicates, delimiter issues) across 100+ customer environments, surfacing the remaining failures with their root cause and reducing data errors by 40%.",
            SCRIPTS, AZURE,
            "Supported 200+ enterprise customers as technical interface between clients, business and engineering; worked with legal and IT on data usage and compliance; ran demos, wrote AI-workflow playbooks and mentored 14 interns.",
        ],
        projects=[RESOLVER, TWM, SCALESIGHT, SEARCH_DOT],
    ),
}

STYLES = {
    # Measured from the original PDFs: the FDE CV was printed on Linux with slightly different metrics.
    "default": dict(fs=13.33, lh=17.75, h1=26.66, h2=14.66, navy="#1f3a5f", side="20mm", gap=2, h1lh=34.66, role="0 0 1px", h2mt=11.5, h2mb=5, head=2),
    "fde": dict(fs=12.8, lh=17.5, h1=28, h2=14.13, navy="#1f3a68", side="19mm", gap=1.5, h1lh=38.2, role="2px 0 -1px", h2mt=11, h2mb=6, head=0.5),
}
CSS = """
@page {{ size: A4; margin: 15mm {side} 15mm {side}; }}
* {{ box-sizing: border-box; }}
body {{ font-family: Arial, "Liberation Sans", Helvetica, sans-serif; font-size: {fs}px; line-height: {lh}px;
       color: #111; margin: 0; }}
a {{ color: inherit; text-decoration: none; }}
h1 {{ font-size: {h1}px; line-height: {h1lh}px; color: {navy}; margin: 0; }}
.role {{ font-weight: bold; font-size: {h2}px; line-height: {rolelh}px; margin: {role}; }}
p {{ margin: 0 0 {gap}px; }}
.contact {{ margin: 0; }}
h2 {{ font-size: {h2}px; line-height: 20px; color: {navy}; margin: {h2mt}px 0 {h2mb}px; padding-bottom: 2px;
     border-bottom: 1px solid {navy}; break-after: avoid; }}
.job, .edu {{ margin-bottom: 4px; }}
.proj {{ margin-bottom: 6px; }}
.head {{ font-weight: bold; margin: 0 0 {head}px; break-after: avoid; }}
.sub {{ font-style: italic; margin: 0 0 {head}px; break-after: avoid; }}
.stack {{ font-weight: normal; font-style: italic; }}
ul {{ margin: 0; padding: 0; list-style: none; }}
li {{ margin: 0 0 {gap}px; padding-left: 13px; position: relative; break-inside: avoid; }}
li::before {{ content: "\\2022"; position: absolute; left: 3px; }}
.edu {{ break-inside: avoid; }}
sup {{ font-size: 0.7em; line-height: 0; vertical-align: 0.45em; }}
.edu .head {{ margin: 0; }}
"""


def esc(s: str) -> str:
    return html.escape(s, quote=False).replace("&lt;sup&gt;", "<sup>").replace("&lt;/sup&gt;", "</sup>")


def bullets(items: list[str]) -> str:
    return "<ul>" + "".join(f"<li>{esc(b)}</li>" for b in items) + "</ul>"


def page(cv: dict, style: dict) -> str:
    css = CSS.format(rolelh=style["lh"] + 4, **style)
    skills = "".join(f"<p><b>{esc(k)}:</b> {esc(v)}</p>" for k, v in cv["skills"])
    projects = "".join(
        f'<div class="proj"><p class="head">{esc(t)} | <span class="stack">{esc(s)}</span></p>{bullets(b)}</div>'
        for t, s, b in cv["projects"]
    )
    edu = "".join(f'<div class="edu"><p class="head">{esc(a)}</p><p>{esc(b)}</p></div>' for a, b in EDUCATION)
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<title>Eshaa Venkatesh – CV</title><style>{css}</style></head><body>
<h1>ESHAA VENKATESH</h1>
<p class="role">{esc(cv["role"])}</p>
<p class="contact">{CONTACT[0]}</p><p class="contact">{CONTACT[1]}</p>
<h2>PROFESSIONAL SUMMARY</h2><p>{esc(cv["summary"])}</p>
<h2>SKILLS</h2>{skills}
<h2>PROFESSIONAL EXPERIENCE</h2>
<div class="job"><p class="head">{esc(CAPMONT[0])}</p><p class="sub">{esc(CAPMONT[1])}</p>{bullets(cv["capmont"])}</div>
<div class="job"><p class="head">{esc(BY)}</p><p class="sub">{esc(cv["by_role"])}</p>{bullets(cv["by"])}</div>
<h2>PROJECTS</h2>{projects}
<h2>EDUCATION</h2>{edu}
<h2>LANGUAGES</h2><p>{esc(LANGUAGES)}</p>
</body></html>"""


for pdf, cv in CVS.items():
    out = OUT / (Path(pdf).stem + ".html")
    out.write_text(page(cv, STYLES["fde" if "Forward" in pdf else "default"]), encoding="utf-8")
    print(out, "->", pdf)
