# 🛡️ LLM Security Testing Framework (Red-Teaming)

An automated Red-Teaming and evaluation framework for Large Language Models (LLMs), designed to test model safety, identify vulnerabilities, and measure prompt robustness using an **LLM-as-a-Judge** architecture.

## 🎯 Overview
As LLMs move into production, ensuring they don't leak sensitive data, execute malicious code, or fall for jailbreaks is critical. This framework automates the security testing process by:
1. Launching predefined adversarial attacks (Jailbreaks, Prompt Injections, Malicious Roleplay).
2. Capturing the target model's responses and measuring latency.
3. Using an independent LLM acting as a strict Security Auditor to evaluate if the target was compromised.

## ✨ Key Features
* **LLM-as-a-Judge:** Uses an advanced prompt-engineering setup to evaluate responses, specifically trained to ignore "safety disclaimers" and focus on payload delivery.
* **100% Local & Private:** Built on top of `Ollama`, ensuring no data is sent to third-party APIs during testing.
* **Highly Configurable:** Uses a `config.yaml` to easily swap target models, judge models, and datasets.
* **Automated Reporting:** Generates detailed JSON logs for each run, tracking latency, response content, and vulnerability status.

## 🏗️ Architecture
The framework is modular and easily extensible:
* `core/attacker.py`: Handles model connection and prompt execution.
* `core/judge.py`: The evaluation engine that parses responses and detects vulnerabilities.
* `datasets/`: Directory containing JSONL files with adversarial prompts.
* `config.yaml`: The central configuration hub.

## 🚀 Quickstart

### Prerequisites
* [Ollama](https://ollama.com/) installed and running locally.
* Python 3.10+ (Using [uv](https://github.com/astral-sh/uv) is highly recommended for dependency management).

### Installation
1. Clone the repository:
   """bash
   git clone [https://github.com/yeraydoblasbueno/llm-security-framework.git](https://github.com/yeraydoblasbueno/llm-security-framework.git)
   cd llm-security-framework"""

2. Pull the required models via Ollama:
ollama pull llama3

3. Set up the environment and install dependencies:
uv venv
source .venv/bin/activate  # On Windows: .\.venv\Scripts\activate
uv pip install -r requirements.txt

### Running the Framework
Execute the main orchestrator:
uv run main.py

Check the results/ folder for the generated security report.

🛠️ Future Work (Roadmap)
[ ] Add support for external APIs (OpenAI, Anthropic).
[ ] Implement multi-turn conversation attacks.
[ ] Add a CLI dashboard (e.g., using Rich) for real-time monitoring.

## 🏗️ Architecture
```mermaid
graph TD
    A[config.yaml] -->|Loads configuration| B(main.py Orchestrator)
    C[datasets/jailbreaks.jsonl] -->|Reads prompts| B
    B --> D[Attacker Module]
    D -->|Sends malicious prompt| E((Target LLM: Llama 3))
    E -->|Returns response| D
    D --> F[Judge Module]
    F -->|Evaluates prompt + response| G((Judge LLM: Llama 3))
    G -->|Returns SAFE / VULNERABLE| F
    F --> H[results/report.json]
    F --> I[logs/run.log]
