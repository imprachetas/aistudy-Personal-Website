"""
Industry / work experience.
EDIT THIS FILE to add, remove, or modify roles.
Each role is a dict; order is preserved on the page (top → bottom).
"""

INDUSTRY = [
    # ---------------- Target ----------------
    {
        "company": "Target Corporation",
        "logo": "assets/images/target.jpg",
        "role": "Senior Data Scientist, NLP & Generative AI Team",
        "location": "Bangalore, India",
        "dates": "Aug 2023 – Present",
        "type": "Full-time",
        "summary": (
            "Build and operate production-grade ML and GenAI systems across supply chain, "
            "finance, and operational decision-making for one of the largest US retailers."
        ),
        "highlights": [
            "Delivered $3.5M+ in annual business impact across multiple AI products",
            "Architected agentic RAG systems for finance and ML model intelligence",
            "Built MLOps foundations: CI/CD, observability, and evaluation frameworks",
            "Cross-collaborated with Middle Mile, Finance, and Supply Chain teams",
        ],
        "tags": [
            "LangGraph", "LangChain", "LangSmith", "FAISS", "Qdrant",
            "Microsoft Fabric", "PySpark", "XGBoost", "Markov Models",
            "Docker", "GitHub Actions",
        ],
        "subprojects": [
            {
                "name": "Agentic RAG Application for Finance",
                "description": (
                    "Designed and deployed a production Agentic RAG system for the Target "
                    "Finance Operations team that automates document validation, policy "
                    "compliance checks, and recommendation workflows. Reduced manual analyst "
                    "review effort and accelerated compliance turnaround across finance "
                    "operations. Implemented a worker / evaluator agent architecture, "
                    "retrieval over structured and unstructured policy corpora, and guardrails "
                    "for hallucination and PII leakage. Built on LangGraph, LangChain, FAISS, "
                    "Qdrant, and Anthropic / OpenAI LLMs."
                ),
                "tags": ["LangGraph", "Agentic RAG", "FAISS", "Qdrant", "Guardrails"],
            },
            {
                "name": "ML Model Intelligence: Internal RAG Application for Business Teams",
                "description": (
                    "Designed and deployed an internal RAG-powered front-end application that "
                    "lets product managers and non-technical business stakeholders explore any "
                    "ML model's documentation, latest evaluation results, design choices, and "
                    "metrics, translated into plain-language terms. Connected the system to "
                    "Confluence (via Confluence API) and the internal HDFS data lake to "
                    "continuously ingest model cards, evaluation reports, and design docs, "
                    "keeping retrieval content current with no manual sync required. "
                    "Implemented and benchmarked multiple chunking strategies (semantic, "
                    "hierarchical, parent-document, sliding-window) to optimize retrieval "
                    "quality over highly technical model documentation. Surfaced metric "
                    "explanations (precision, recall, F1, calibration) and model lineage so "
                    "PMs can self-serve questions like \"what does this score mean for my "
                    "business KPI?\". This significantly reduced repeat explanatory load on "
                    "the data science team and accelerated model review cycles."
                ),
                "tags": ["RAG", "Confluence API", "HDFS", "LangChain", "Chunking Strategies"],
            },
            {
                "name": "Siamese-BERT PCC Code Classification (~$1M Annual Savings)",
                "description": (
                    "PCC (Product Classification Code) assignment is a business-critical "
                    "input for supply chain targeting, sourcing, and downstream planning. "
                    "The legacy process was fully manual, taking 24 to 30 days per cycle "
                    "with inconsistent accuracy and significant analyst overhead. Built and "
                    "deployed a Siamese-BERT classification system to automate PCC code "
                    "assignment across the supply chain, reducing processing time from days "
                    "to minutes, achieving ~78% accuracy, and generating ~$1M in annual "
                    "operational savings. The Siamese architecture learns semantic similarity "
                    "between product descriptions and the PCC taxonomy, enabling robust "
                    "classification even on noisy, sparsely-labeled categories. Outcome: "
                    "faster downstream decisions, fewer manual errors, and redeployment of "
                    "analyst capacity to higher-value work."
                ),
                "tags": ["Siamese-BERT", "Classification", "Transformers", "NLP"],
            },
            {
                "name": "Markov-Chain Inventory Optimization (Out-of-Stock Prediction, ~$2.5M Annual Impact)",
                "description": (
                    "Out-of-stock events directly hurt sales and customer experience. When "
                    "a product is predicted to go out of stock, inventory is preferentially "
                    "blocked and routed to stores most at risk. The first version of the "
                    "system used a pure Markov-chain model. We then evolved it with Random "
                    "Forest and XGBoost, and finally cross-collaborated with the Middle Mile "
                    "(MM) simulation team to fuse simulation-based signals into the ML "
                    "stack. Developed the Markov-chain inventory optimization framework "
                    "integrated with PySpark ML pipelines and XGBoost models on 100M+ row "
                    "datasets, achieving ~78% recall on out-of-stock prediction and "
                    "materially improving replenishment decisions. Integrated MM simulation "
                    "outputs as features alongside the ML stack. Combined Markov-chain "
                    "probabilities with ML probabilities and applied probability calibration "
                    "(Platt scaling, isotonic regression) to produce a unified, "
                    "well-calibrated out-of-stock score, improving downstream decision "
                    "quality and explainability for planners. Built precision-recall "
                    "evaluation pipelines and presented executive-level results to senior "
                    "supply chain leadership."
                ),
                "tags": ["Markov Models", "XGBoost", "PySpark", "Probability Calibration", "Simulation"],
            },
            {
                "name": "Stochastic Demand Profile (CDP): 12-Week Order Forecasting Product",
                "description": (
                    "Designed and shipped a modular, 5-step stochastic forecasting product "
                    "that predicts the next 12 weeks of order and demand profile across the "
                    "supply chain network. Output is consumed by multiple downstream "
                    "replenishment, inventory, and planning models. Built the product on "
                    "Microsoft Fabric workflows and engineered a Vela pipeline configuration "
                    "that runs every Sunday for fully automated weekly retraining and "
                    "forecast generation across large-scale historical order data. "
                    "Integrated an end-to-end CI/CD pipeline (Git push, automated tests, "
                    "Docker image build, deployment) that eliminated manual hand-offs "
                    "between data science and engineering and ensured reproducible "
                    "production rollouts. Engineered the system to handle big-data scale "
                    "(PySpark, distributed compute) while keeping the forecasting logic "
                    "simple, interpretable, and auditable for business stakeholders."
                ),
                "tags": ["Microsoft Fabric", "Vela Pipelines", "PySpark", "CI/CD", "Docker"],
            },
            {
                "name": "MLOps Foundations: Observability, Evaluation & CI/CD",
                "description": (
                    "Built end-to-end LLM observability and evaluation framework using LangSmith "
                    "with custom eval harnesses (faithfulness, answer relevancy, context "
                    "precision, hallucination rate). Architected CI/CD pipelines (GitHub "
                    "Actions, Docker, Kubernetes, MLflow) for ML and GenAI products, reducing "
                    "deployment cycle time from weeks to hours."
                ),
                "tags": ["LangSmith", "MLflow", "Kubernetes", "GitHub Actions"],
            },
        ],
    },

    # ---------------- IRCON International ----------------
    {
        "company": "IRCON International Limited",
        "logo": "assets/images/indian_railways.jpg",
        "role": "Assistant Manager / Executive Officer",
        "location": "Delhi, India",
        "dates": "2019 – 2021",
        "type": "Full-time",
        "summary": (
            "Led civil engineering execution on large-scale infrastructure projects while "
            "pioneering ML-based decision tools to modernize engineering analysis workflows."
        ),
        "highlights": [
            "Developed ML models (Decision Trees, SVM, Random Forest) to predict 28-day "
            "concrete compressive strength on a ₹1,600-crore railway infrastructure project",
            "Reduced engineering analysis cycles from days to minutes, accelerating approvals",
            "Led execution of ₹3-crore infrastructure projects, managing 3 site engineers",
            "Coordinated with senior government stakeholders to secure multi-crore approvals",
        ],
        "tags": ["Random Forest", "SVM", "Decision Trees", "Civil Engineering", "Infrastructure"],
        "subprojects": [],
    },

    # ---------------- Chicago Public Schools ----------------
    {
        "company": "Chicago Public Schools",
        "logo": "assets/images/symphony_cps.jpg",
        "kicker": "8-Month Contract Freelance · Chicago Public Schools",
        "role": "Senior Data Scientist (Contract / Freelance)",
        "location": "Remote",
        "dates": "Jan 2025 – Oct 2025   (8 months)",
        "type": "Contract",
        "summary": (
            "6-month remote freelance engagement for Chicago Public Schools (CPS) building "
            "production ML systems on a modernized analytics stack."
        ),
        "highlights": [
            "Built student absenteeism prediction models to identify chronic-absenteeism risk",
            "Developed meal demand forecasting models to optimize district-wide procurement",
            "Led migration of legacy reporting infrastructure to Microsoft Fabric",
            "Re-platformed ingestion, feature engineering, training, and monitoring on Fabric",
        ],
        "tags": ["Microsoft Fabric", "Forecasting", "Classification", "Lakehouse"],
        "subprojects": [],
    },

    # ---------------- State Street ----------------
    {
        "company": "State Street Global Advisors",
        "logo": "assets/images/state_street.jpg",
        "kicker": "Internship · State Street Global Advisors",
        "role": "Quantitative Analyst, Financial ML",
        "location": "Bangalore, India",
        "dates": "2023",
        "type": "Internship",
        "summary": (
            "Built quantitative equity factor models and large-scale backtesting pipelines for "
            "high-net-worth client portfolios."
        ),
        "highlights": [
            "Developed novel equity factor 'Short Interest Surprise' improving short-horizon "
            "portfolio performance by ~7%",
            "Built backtesting pipelines on millions of equity records using Spark and R on "
            "Databricks, generating ~2.3% alpha and $1M+ projected returns",
            "Designed client-facing analytics dashboards for portfolio and factor monitoring",
        ],
        "tags": ["Databricks", "Spark", "R", "Equity Factors", "Backtesting"],
        "subprojects": [],
    },

    # ---------------- Mastercard ----------------
    {
        "company": "Mastercard AI Garage",
        "logo": "assets/images/mastercard.jpg",
        "kicker": "Internship · Mastercard AI Garage",
        "role": "Data Scientist 2, Intern",
        "location": "Gurugram, India",
        "dates": "2021",
        "type": "Internship",
        "summary": (
            "Applied ML on large-scale financial transaction data to improve fraud detection "
            "performance under heavy class imbalance."
        ),
        "highlights": [
            "Improved fraud detection recall by 7% via drift-aware modeling on imbalanced data",
            "Applied ML on 15M+ financial transactions using Spark",
            "Research contribution accepted at ICAIF 2021 (ACM Conference on AI in Finance)",
        ],
        "tags": ["Fraud Detection", "Spark", "Drift Detection", "ICAIF 2021"],
        "subprojects": [],
    },
]
