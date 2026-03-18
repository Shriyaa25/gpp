import requests
import json
import os

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3.2:3b"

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

def generate_response(prompt):
    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False
    }
    try:
        response = requests.post(OLLAMA_URL, json=payload, timeout=30)
        response.raise_for_status()
        return response.json().get("response", "Error: No response").strip()
    except Exception as e:
        return f"Error connecting to Ollama: {str(e)}"

def main():
    zero_shot_template = load_template("zero_shot_template.txt")
    one_shot_template = load_template("one_shot_template.txt")
    
    results = []
    
    print("Starting response generation...")
    for i, query in enumerate(QUERIES, 1):
        print(f"Processing Query {i}/20: {query}")
        
        # Zero-Shot
        zero_shot_prompt = zero_shot_template.replace("{{query}}", query)
        zero_shot_response = generate_response(zero_shot_prompt)
        results.append({
            "num": i,
            "query": query,
            "method": "Zero-Shot",
            "response": zero_shot_response
        })
        
        # One-Shot
        one_shot_prompt = one_shot_template.replace("{{query}}", query)
        one_shot_response = generate_response(one_shot_prompt)
        results.append({
            "num": i,
            "query": query,
            "method": "One-Shot",
            "response": one_shot_response
        })
    
    # Save to a format that can be easily turned into eval/results.md
    with open("eval/raw_results.json", "w") as f:
        json.dump(results, f, indent=2)
    
    print("Generation complete. Results saved to eval/raw_results.json")

if __name__ == "__main__":
    if not os.path.exists("eval"):
        os.makedirs("eval")
    main()
