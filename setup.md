# Setup Instructions

To run this chatbot locally, follow these steps:

## 1. Install Ollama
Download and install Ollama from [ollama.com](https://ollama.com).

## 2. Pull the Llama 3.2 Model
Open your terminal and run:
```bash
ollama pull llama3.2:3b
```

## 3. Start the Ollama Server
Usually, Ollama runs in the background. If not, start it:
```bash
ollama serve
```

## 4. Install Python Dependencies
The `chatbot.py` script uses the `requests` library. Install it using pip:
```bash
pip install requests
```

## 5. Run the Chatbot
Execute the script to process queries:
```bash
python chatbot.py
```
Check the `eval/results.md` file for the output.
