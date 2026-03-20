import requests
import json

OLLAMA_ENDPOINT = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:3b"

queries = [
    "Is there a way to cancel my order after it has been placed?",
    "Can I return a product if I have already opened the packaging?",
    "My discount code is not working at checkout. What should I do?",
    "How do I track the shipping status of my recent order?",
    "Does your store offer free shipping on all orders?",
    "I received the wrong item in my delivery. How do I get the correct one?",
    "Can I change my delivery address after placing an order?",
    "How long does standard shipping usually take?",
    "My account is not letting me log in. How do I reset my password?",
    "Is it possible to pay using two different payment methods for one order?",
    "I was charged twice for the same order. How do I get a refund?",
    "Does your store ship internationally?",
    "How do I update my billing information saved on my account?",
    "Can I exchange a product for a different size instead of returning it?",
    "My order says delivered but I have not received anything.",
    "How do I apply a gift card to my purchase?",
    "Are there any ongoing discount offers or seasonal sales right now?",
    "How do I delete my account from your store permanently?",
    "Can I buy a product now and pay for it later using instalments?",
    "How do I contact customer support if I have an urgent issue with my order?"
]


def query_ollama(prompt):
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }
    try:
        response = requests.post(OLLAMA_ENDPOINT, json=payload)
        response.raise_for_status()
        return json.loads(response.text).get("response", "").strip()
    except requests.exceptions.RequestException as e:
        print(f"Error querying Ollama: {e}")
        return "Error: Could not get a response from the model."


def load_template(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read()


def main():
    zero_shot_template = load_template("prompts/zero_shot_template.txt")
    one_shot_template = load_template("prompts/one_shot_template.txt")

    with open("eval/results.md", "w", encoding="utf-8") as results_file:
        results_file.write("# Evaluation Results\n\n")
        results_file.write("## Scoring Rubric\n\n")
        results_file.write("- **Relevance (1-5)**: How well does the response address the customer's query? (1 = Irrelevant, 5 = Perfectly relevant)\n")
        results_file.write("- **Coherence (1-5)**: Is the response grammatically correct and easy to understand? (1 = Incoherent, 5 = Flawless)\n")
        results_file.write("- **Helpfulness (1-5)**: Does the response provide a useful, actionable answer? (1 = Not helpful, 5 = Very helpful)\n\n")
        results_file.write("## Results Table\n\n")
        results_file.write("| Query # | Customer Query | Prompting Method | Response | Relevance (1-5) | Coherence (1-5) | Helpfulness (1-5) |\n")
        results_file.write("|---------|---------------|-----------------|----------|-----------------|-----------------|-------------------|\n")

        for i, query in enumerate(queries, start=1):
            print(f"Processing query {i}/20: {query}")

            zero_shot_prompt = zero_shot_template.replace("{query}", query)
            zero_shot_response = query_ollama(zero_shot_prompt)
            print(f"  Zero-Shot done.")

            one_shot_prompt = one_shot_template.replace("{query}", query)
            one_shot_response = query_ollama(one_shot_prompt)
            print(f"  One-Shot done.")

            zs_clean = zero_shot_response.replace("|", "-").replace("\n", " ")
            os_clean = one_shot_response.replace("|", "-").replace("\n", " ")

            results_file.write(f"| {i} | {query} | Zero-Shot | {zs_clean} | | | |\n")
            results_file.write(f"| {i} | {query} | One-Shot | {os_clean} | | | |\n")

    print("\nAll queries processed. Results saved to eval/results.md")


if __name__ == "__main__":
    main()