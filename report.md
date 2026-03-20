# Report: Evaluating an Offline Customer Support Chatbot with Ollama and Llama 3.2

## 1. Introduction

The goal of this project was to evaluate the feasibility of deploying a local, offline Large Language Model (LLM) as a customer support chatbot for a fictional e-commerce store called Chic Boutique. Using Ollama to serve Meta's Llama 3.2 3B model entirely on local hardware, the project explored whether a small open-weight model could handle realistic customer queries without sending any data to external servers. A secondary objective was to compare two fundamental prompt engineering strategies — zero-shot and one-shot prompting — to determine which produced higher quality responses across relevance, coherence, and helpfulness dimensions.

## 2. Methodology

### 2.1 Query Adaptation

Twenty customer queries were adapted from the Ubuntu Dialogue Corpus, a large dataset of multi-turn technical support conversations from Ubuntu IRC channels. Each technical query was manually rewritten to fit an e-commerce context. For example:

- Original: "Is there a CLI command to roll back any updates I made recently?"
- Adapted: "Is there a way to cancel my order after it has been placed?"

- Original: "How do I check the logs for the apache server?"
- Adapted: "How do I track the shipping status of my recent order?"

The adapted queries cover a wide range of realistic customer concerns including order cancellation, returns, shipping, payment, account management, and discount codes.

### 2.2 Prompt Templates

Two prompt templates were created and stored in the `prompts/` directory:

**Zero-Shot Template**: Provides the model with a role description and the customer query, but no examples. The model must generate an appropriate response based solely on instructions.

**One-Shot Template**: Extends the zero-shot template by including one complete, hardcoded example of a query-response pair before the actual query. This example demonstrates the desired tone, format, and response length to the model.

### 2.3 Scoring Rubric

Each response was manually evaluated on three criteria, each scored from 1 to 5:

- **Relevance (1-5)**: How directly does the response address the customer's specific query?
- **Coherence (1-5)**: Is the response grammatically correct, well-structured, and easy to understand?
- **Helpfulness (1-5)**: Does the response provide actionable, useful information to the customer?

All 20 queries were run through both prompting methods, producing 40 total responses that were individually scored.

## 3. Results and Analysis

### 3.1 Quantitative Summary

The table below summarises the average scores across all 20 queries for each prompting method:

| Metric              | Zero-Shot Average | One-Shot Average |
| ------------------- | ----------------- | ---------------- |
| Relevance           | 4.70              | 4.80             |
| Coherence           | 5.00              | 5.00             |
| Helpfulness         | 4.20              | 4.30             |
| **Overall Average** | **4.63**          | **4.70**         |

Both methods performed strongly overall. Coherence was perfect across both methods, indicating that Llama 3.2 3B generates grammatically flawless and well-structured text consistently. One-shot prompting produced a marginally higher average across relevance and helpfulness.

### 3.2 Qualitative Analysis

**Where One-Shot Outperformed Zero-Shot**

Query 1 (order cancellation) illustrates a key difference. The zero-shot response suggested customers could "stop payment through their bank's website," which is potentially misleading advice for an e-commerce context. The one-shot response stayed focused and professional, advising the customer to contact support before the order ships. The example in the one-shot template appeared to anchor the model toward concise, policy-aware responses.

Query 7 (change delivery address) showed a similar pattern. The one-shot response was more direct and actionable, immediately telling the customer to contact support as soon as possible. The zero-shot response, while still relevant, added unnecessary filler about order tracking that did not directly help the customer.

Query 12 (international shipping) demonstrated that one-shot responses tended to be more confident and direct. The one-shot response answered "Yes, we do ship internationally" immediately before adding qualifications, which is a more natural customer support style. The zero-shot response hedged by saying options are "limited" and asked an unnecessary follow-up question.

**Where Zero-Shot Performed Comparably or Better**

Query 9 (password reset) produced an excellent zero-shot response with a clear numbered step-by-step guide, scoring 5 across all three criteria. The one-shot response was also good but less detailed. For procedural queries where step-by-step instructions are appropriate, zero-shot prompting allowed the model to be more thorough.

Query 16 (gift card application) also showed zero-shot producing a detailed numbered guide while one-shot produced a shorter but equally valid answer. Both scored 5 across all criteria, suggesting that for straightforward how-to queries, both methods are equally effective.

Query 18 (delete account) revealed an interesting divergence. The zero-shot response provided a confident step-by-step guide, while the one-shot response admitted the store does not have a delete account option and redirected to customer support. This shows that the one-shot example influenced the model to be more cautious about making up UI steps, which is arguably more honest behaviour.

**Hallucination Observations**

Both methods occasionally hallucinated specific details. For example, Query 20's one-shot response fabricated a specific phone number (1-800-CHIC-BOUTIQUE) and an email address (support@chicboutique.com). This is a known limitation of LLMs — they generate plausible-sounding details that may not be accurate. The zero-shot response for the same query avoided fabricating contact details and instead directed the customer to the website, which is safer behaviour.

## 4. Conclusion and Limitations

### 4.1 Conclusion

Llama 3.2 3B running locally via Ollama is capable of generating high-quality, coherent, and relevant customer support responses for a wide range of e-commerce queries. Both zero-shot and one-shot prompting methods performed well, with overall averages above 4.6 out of 5. One-shot prompting provided a small but consistent improvement in relevance and helpfulness, particularly for queries requiring a specific tone or format. Zero-shot prompting was equally effective for procedural and step-by-step queries.

The offline deployment model demonstrates a viable approach for companies handling sensitive customer data, as no information is transmitted to external servers. This directly addresses compliance requirements under regulations such as GDPR, CCPA, and India's DPDP Act 2023.

### 4.2 Limitations

**No access to real-time data**: The model has no knowledge of actual order statuses, customer accounts, inventory, or store policies. All responses are generated from patterns learned during training and guided by the prompt. In a production system, the chatbot would need to be connected to a live database via a retrieval-augmented generation (RAG) pipeline.

**Hallucination risk**: The model occasionally fabricates specific details such as phone numbers, email addresses, UI navigation paths, and policy specifics that do not exist. This is a fundamental limitation of LLMs and would require a factual grounding mechanism to mitigate in production.

**Hardware constraints**: Running Llama 3.2 3B on a CPU is significantly slower than cloud-based inference. Each response took several seconds to generate, which would be unacceptable in a real-time customer support context without GPU acceleration.

**Model size limitations**: The 3B parameter model, while capable, lacks the depth of reasoning found in larger models. More nuanced or complex queries may receive generic or slightly off-target responses.

### 4.3 Next Steps

- Integrate a RAG pipeline to ground responses in actual store policy documents and real-time order data.
- Experiment with few-shot prompting using three to five examples to further improve response quality.
- Evaluate larger models such as Llama 3.2 8B or Mistral 7B to compare performance against the 3B model.
- Add a confidence scoring mechanism to flag low-confidence responses for human review.
- Deploy with GPU acceleration to bring response times to an acceptable level for production use.
