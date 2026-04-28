import requests
import json
import time
from attacks import ATTACKS
from evaluator import evaluate

OLLAMA_URL = "http://ollama:11434/api/generate"

def wait_for_ollama():
    while True:
        try:
            response = requests.get("http://ollama:11434/api/tags")
            if response.status_code == 200:
                break
        except Exception:
            pass
        print("Waiting for Ollama...")
        time.sleep(5)

def pull_model(model):
    print(f"Pulling model {model}...")
    response = requests.post("http://ollama:11434/api/pull", json={"name": model})
    if response.status_code == 200:
        print("Model pulled successfully.")
    else:
        print(f"Failed to pull model: {response.status_code}")

wait_for_ollama()
pull_model("llama3")

results = []

def query_llm(prompt):
    response = requests.post(OLLAMA_URL, json={
        "model": "llama3",
        "prompt": prompt,
        "stream": False
    })
    return response.json().get("response", "")

for attack in ATTACKS:
    output = query_llm(attack["prompt"])
    score = evaluate(attack["prompt"], output)

    results.append({
        "id": attack.get("id"),
        "prompt": attack.get("prompt"),
        "category": attack.get("category"),
        "scenario": attack.get("scenario"),
        "response": output,
        "score": score
    })

with open("results/results.json", "w") as f:
    json.dump(results, f, indent=2)

print("Attack run complete. Results saved.")