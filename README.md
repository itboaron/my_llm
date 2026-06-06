#  AI Java Architect: Design Pattern Refactorer

An AI-driven software engineering tool designed to automatically analyze "smelly" or poorly structured Java code and refactor it using industry-standard Design Patterns. 

##  Project Overview

Writing clean, scalable code is a core challenge in software engineering. This project leverages Large Language Models (LLMs) to act as a "Senior Java Architect." The user uploads a `.java` file, selects a target Design Pattern (e.g., Strategy, State, Adapter), and the system returns fully refactored, production-ready code along with the architectural rationale.

##  Project Evolution & Architecture

This project is built in two distinct phases to demonstrate both rapid prototyping and deep Machine Learning engineering:

### Phase 1: The MVP (Current State)
Currently, the application operates using a **Cloud API (DeepSeek/OpenAI)**. 
* **Dynamic Prompting:** The system uses a highly modular prompt generation engine (`role_promet.py`). It dynamically injects Few-Shot examples based on the specific Design Pattern the user selects via the UI.
* **Robust Parsing:** Uses custom Regex utilities to isolate the generated Java code from the LLM's conversational text, ensuring the output is downloadable and immediately compilable.
* **Interactive UI:** Built with Streamlit, allowing users to tweak ML hyperparameters (`Temperature`, `Top-P`) in real-time.

### Phase 2: Local Fine-Tuning & Model Evaluation (Next Steps & Roadmap)
The ultimate vision of this project is to run entirely on a **Local LLM**. 
Instead of relying on heavy Prompt Engineering via an API, the next phase involves:
1. **Data Engineering:** Extracting and cleaning a massive dataset of Java Design Patterns from open-source repositories using custom Python scripts.
2. **Fine-Tuning (Google Colab):** Training a quantized local model (via frameworks like LoRA/QLoRA) specifically on Java architectural patterns.
3. **A/B Testing & Evaluation:** Running the new Fine-Tuned local model side-by-side with the current Zero-Shot/Few-Shot API model to empirically measure and compare the improvements in code generation, compilation success rates, and architectural accuracy.

##  Key Features

* **Side-by-Side UI:** Compare original "smelly" code with the newly refactored code.
* **Pattern Selection:** Choose from multiple patterns (Strategy, State, Abstract Factory, etc.).
* **Hyperparameter Tuning:** Control the model's creativity and precision via UI sliders.
* **Automated Code Extraction:** The system outputs pure `.java` code ready for download, separating it from the LLM's text explanation.
* **Secure Architecture:** API keys are decoupled from the main codebase using Streamlit secrets.

##  Tech Stack

* **Frontend:** Streamlit
* **Backend:** Python 3.x
* **AI/ML:** OpenAI SDK (adapted for DeepSeek Coder API), Prompt Engineering, Few-Shot Learning
* **Future ML Stack:** Google Colab, HuggingFace, Ollama (Local deployment)

##  Getting Started

### Prerequisites
* Python 3.8+
* A valid DeepSeek or OpenAI API Key

### Installation

1. Clone the repository:
   ```bash
   git clone [https://github.com/YourUsername/AI-Java-Architect.git](https://github.com/YourUsername/AI-Java-Architect.git)
   cd AI-Java-Architect
