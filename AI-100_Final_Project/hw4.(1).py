import requests
import json

def query_ollama(prompt, model="llama3.2", temperature=0.7):
    """Send a prompt to local Ollama and return the response."""
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": model,
            "prompt": prompt,
            "stream": False,
            "options": {"temperature": temperature}
        }
    )
    return response.json()["response"]


def run_experiment(title, prompt, kwargs):
    print(f"\n{'='60}")
    print(f"EXPERIMENT: {title}")
    print(f"{'='60}")
    print(f"PROMPT: {prompt}")
    print(f"PARAMS: {kwargs}")
    print(f"\nRESPONSE:")
    print(query_ollama(prompt, kwargs))


if name == "main":
    # Experiment 1: Factual recall
    run_experiment(
        "Factual Q&A",
        "What is the capital of Australia, and what is its population?"
    )

    # Experiment 2: Reasoning
    run_experiment(
        "Multi-step reasoning",
        "A store sells apples for $2 each and oranges for $3 each. "
        "If I buy 4 apples and 5 oranges, what's the total? Show your work."
    )

    # Experiment 3: Creative generation
    run_experiment(
        "Creative writing",
        "Write a haiku about debugging Python code."
    )

    # Experiment 4: Temperature comparison (same prompt, different temps)
    creative_prompt = "Give me a one-sentence pitch for a new startup."
    run_experiment("Low temperature (0.1)", creative_prompt, temperature=0.1)
    run_experiment("High temperature (1.2)", creative_prompt, temperature=1.2)

    # Experiment 5: Chain-of-thought prompting
    tricky_q = "If 5 machines make 5 widgets in 5 minutes, how long do 100 machines take to make 100 widgets?"
    run_experiment("Without CoT", tricky_q)
    run_experiment("With CoT", tricky_q + " Let's think step by step.")
﻿
