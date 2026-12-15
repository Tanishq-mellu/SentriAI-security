# SentriAI-security

AI-powered platform for evaluating the security of Large Language Models with threat intelligence, behavioral analytics, MITRE ATLAS mapping, and compliance monitoring.

## Overview

SentriAI-security provides a modular workflow to assess Large Language Model (LLM) resilience against adversarial attacks and policy drift:

- **Security Evaluation (`src/evals/`):** Runs adversarial probes, red-teaming suites, and regression checks against target models.
- **Threat Intelligence (`src/threat_intel/`):** Ingests and normalizes external advisories, vulnerability indicators, and emerging LLM attack patterns.
- **Behavioral Analytics (`src/analytics/`):** Tracks response anomalies, output/tool-call drift, and multi-turn evasion signals.
- **MITRE ATLAS Mapping (`src/mapping/`):** Maps test suites, behaviors, and findings to MITRE ATLAS tactics and techniques.
- **Compliance Monitoring (`src/compliance/`):** Evaluates telemetry and test outcomes against frameworks such as OWASP Top 10 for LLM, NIST AI RMF, and ISO/IEC 42001.

## Repository Structure

```text
SentriAI-security/
├── src/
│   ├── evals/          # Evaluation runners and probe suites
│   ├── threat_intel/   # Threat feed connectors and normalizers
│   ├── analytics/      # Behavioral drift and anomaly scoring
│   ├── mapping/        # MITRE ATLAS resolvers and taggers
│   └── compliance/     # Policy evaluators and compliance reporting
├── mappings/
│   └── mitre_atlas/    # MITRE ATLAS mapping definitions
├── policies/
│   └── compliance/     # Compliance rules and baseline policies
├── evals/              # Sample prompt/probe datasets
├── tests/              # Unit and integration tests
├── docs/               # Architecture notes and diagrams
└── .github/workflows/  # CI pipelines (linting and tests)

git clone [https://github.com/Tanishq-mellu/SentriAI-security.git](https://github.com/Tanishq-mellu/SentriAI-security.git)
cd SentriAI-security

python -m venv .venv
source .venv/Scripts/activate  # On Linux/macOS: source .venv/bin/activate

pip install --upgrade pip
pip install -e ".[dev]"
cp .env.example .env

pytest
ruff check .

Team Members:

Tanishq Pramod Meshram
Adit Gupta
Shobhit Pathak
Satwik Ranjan
