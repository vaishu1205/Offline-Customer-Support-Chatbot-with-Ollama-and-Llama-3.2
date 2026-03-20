# Offline Customer Support Chatbot with Ollama and Llama 3.2

## Overview

This project builds a fully offline, privacy-preserving customer support chatbot for a fictional e-commerce store called Chic Boutique. It uses Ollama to serve Meta's Llama 3.2 3B model entirely on local hardware, ensuring no customer data is ever sent to external servers. The project explores the feasibility of local LLM deployment for customer support and compares two fundamental prompt engineering strategies: zero-shot and one-shot prompting.

## Key Features

- Fully offline inference using Ollama and Llama 3.2 3B
- Zero-shot and one-shot prompt engineering comparison
- 20 realistic e-commerce customer queries adapted from the Ubuntu Dialogue Corpus
- Manual evaluation across three criteria: Relevance, Coherence, and Helpfulness
- Results logged to a structured markdown table in `eval/results.md`

## Project Structure

```
offline-chatbot/
├── prompts/
│   ├── zero_shot_template.txt
│   └── one_shot_template.txt
├── eval/
│   └── results.md
├── chatbot.py
├── setup.md
├── report.md
└── README.md
```

## Methodology

Twenty customer queries were manually adapted from the Ubuntu Dialogue Corpus, a large dataset of multi-turn technical support conversations. Each technical query was rewritten to fit a realistic e-commerce scenario. For example, "How do I check the logs for the apache server?" was adapted to "How do I track the shipping status of my recent order?"

Each query was sent to the Llama 3.2 3B model twice — once using a zero-shot prompt template and once using a one-shot prompt template. Responses were manually scored on Relevance, Coherence, and Helpfulness using a 1 to 5 scale.

## Key Findings

- Both prompting methods produced high quality responses with overall averages above 4.6 out of 5
- One-shot prompting achieved a marginally higher average score of 4.70 compared to 4.63 for zero-shot
- Coherence was perfect across both methods, scoring 5.00 on average
- One-shot prompting produced more concise and policy-aware responses
- Zero-shot prompting was equally effective for procedural and step-by-step queries
- Both methods occasionally hallucinated specific details such as phone numbers and UI navigation paths

## Limitations

- No access to real-time order data or store policies
- Occasional hallucination of specific details
- Slow inference speed when running on CPU without GPU acceleration
- Model size of 3B parameters limits reasoning depth for complex queries

## Setup and Usage

See [setup.md](setup.md) for full installation and usage instructions.

## Technologies Used

- Python 3.9+
- Ollama 0.18.0
- Llama 3.2 3B
- Hugging Face Datasets
- requests library

## References

- [Ollama Official Website](https://ollama.com)
- [Ollama API Documentation](https://github.com/ollama/ollama/blob/main/docs/api.md)
- [Ubuntu Dialogue Corpus](https://huggingface.co/datasets/sedthh/ubuntu_dialogue_qa)
- [Prompt Engineering Guide](https://www.promptingguide.ai)
