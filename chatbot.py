import requests
import json
import os

OLLAMA_ENDPOINT = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:3b"

QUERIES = [
    "Where is my order #5521?",
    "I want to return the shoes I bought yesterday. They are too small.",
    "Can I change my shipping address for order #987?",
    "Do you have the blue jacket in size XL?",
    "My discount code 'SUMMER20' isn't working.",
    "How long does shipping take to New York?",
    "I received a damaged item in my package. What should I do?",
    "Can I cancel my subscription?",
    "Are the wireless headphones water-resistant?",
    "I was charged twice for my last purchase.",
    "Is it possible to gift-wrap my order?",
    "What's your return policy?",
    "Do you ship internationally?",
    "I forgot my password and can't log in.",
    "Can I combine two orders into one shipment?",
    "Is there a warranty on the laptop?",
    "The tracking link says delivered, but I don't see my package.",
    "Do you accept PayPal?",
    "Can I pre-order the new gaming console?",
    "What are the dimensions of the coffee table?"
]

def load_template(filename):
    with open(f"prompts/{filename}", "r") as f:
        return f.read()

def query_ollama(prompt):
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False  # We want the full response at once
    }
    try:
        response = requests.post(OLLAMA_ENDPOINT, json=payload)
        response.raise_for_status() # Raise an exception for bad status codes
        # The actual response text is in the 'response' key of the JSON
        return json.loads(response.text).get("response", "").strip()
    except requests.exceptions.RequestException as e:
        print(f"Error querying Ollama: {e}")
        return "Error: Could not get a response from the model."

def main():
    zero_shot_template = load_template("zero_shot_template.txt")
    one_shot_template = load_template("one_shot_template.txt")
    
    results = []
    
    print("Starting response generation...")
    for i, query in enumerate(QUERIES, 1):
        print(f"Processing Query {i}/20: {query}")
        
        # Zero-Shot
        zero_shot_prompt = zero_shot_template.replace("{query}", query)
        zero_shot_response = query_ollama(zero_shot_prompt)
        results.append({
            "num": i,
            "query": query,
            "method": "Zero-Shot",
            "response": zero_shot_response
        })
        
        # One-Shot
        one_shot_prompt = one_shot_template.replace("{query}", query)
        one_shot_response = query_ollama(one_shot_prompt)
        results.append({
            "num": i,
            "query": query,
            "method": "One-Shot",
            "response": one_shot_response
        })
    
    # Write the output table directly to eval/results_unscored.md as requested,
    # without overwriting the user's manual evaluation results in results.md
    with open("eval/results_unscored.md", "w") as f:
        f.write("# Unscored Evaluation Results\n\n")
        f.write("| Query # | Customer Query | Prompting Method | Response | Relevance (1-5) | Coherence (1-5) | Helpfulness (1-5) |\n")
        f.write("|---------|----------------|------------------|----------|-----------------|-----------------|-------------------|\n")
        for r in results:
            response_clean = r['response'].replace("\n", " ") # Keep it on one row in markdown
            f.write(f"| {r['num']} | {r['query']} | {r['method']} | {response_clean} | | | |\n")
    
    print("Generation complete. Results saved to eval/results_unscored.md")

if __name__ == "__main__":
    if not os.path.exists("eval"):
        os.makedirs("eval")
    main()
