
import os, re, json

# 1. Context Engineering: System Prompt
SYSTEM_PROMPT = "You are a careful reasoning assistant. Answer with a final number only in the format: Answer: <number>"

# 2. Prompt Frameworks
def zero_shot(q):
    return f"{SYSTEM_PROMPT}\n\nQuestion: {q}\nAnswer:"

def few_shot(q):
    examples = """Question: What is 12 + 8?
Answer: 20

Question: What is 15 * 3?
Answer: 45

"""
    return f"{SYSTEM_PROMPT}\n\n{examples}Question: {q}\nAnswer:"

def chain_of_thought(q):
    return f"{SYSTEM_PROMPT}\n\nQuestion: {q}\nLet's think step by step, then give Answer: <number>"

PROMPTS = {"zero_shot": zero_shot, "few_shot": few_shot, "chain_of_thought": chain_of_thought}

# 3. Tools Integration
def calculator(expr):
    if not re.fullmatch(r"[0-9+\-*/(). ]+", expr):
        raise ValueError("Unsafe expression")
    return eval(expr)

# 4. LLM Call (mock fallback)
def call_llm(prompt, question):
    api_key = os.getenv("GEMINI_API_KEY")
    if api_key:
        try:
            import google.generativeai as genai
            genai.configure(api_key=api_key)
            model = genai.GenerativeModel("gemini-1.5-flash")
            return model.generate_content(prompt).text
        except Exception as e:
            print("LLM error, using mock:", e)
    expr = question.replace("What is", "").replace("?", "").strip()
    try:
        result = calculator(expr)
    except:
        result = 0
    if "step by step" in prompt:
        return f"Step 1: compute {expr}\nAnswer: {result}"
    return f"Answer: {result}"

def extract_answer(text):
    m = re.search(r"Answer:\s*(-?\d+)", text)
    return int(m.group(1)) if m else None

# 5. Evaluations
EVAL_DATA = [
    {"q": "What is 12 + 8?", "a": 20},
    {"q": "What is 15 * 3?", "a": 45},
    {"q": "What is 100 - 37?", "a": 63},
    {"q": "What is 9 * 9?", "a": 81},
    {"q": "What is 144 / 12?", "a": 12},
    {"q": "What is 25 + 17?", "a": 42},
    {"q": "What is 7 * 8?", "a": 56},
    {"q": "What is 90 - 45?", "a": 45},
    {"q": "What is 13 + 29?", "a": 42},
    {"q": "What is 6 * 14?", "a": 84},
]

def evaluate():
    results = {}
    for name, fn in PROMPTS.items():
        correct = 0
        for item in EVAL_DATA:
            prompt = fn(item["q"])
            output = call_llm(prompt, item["q"])
            if extract_answer(output) == item["a"]:
                correct += 1
        acc = correct / len(EVAL_DATA) * 100
        results[name] = acc
        print(f"{name}: {correct}/{len(EVAL_DATA)} = {acc:.0f}%")
    with open("results.json", "w") as f:
        json.dump(results, f, indent=2)
    return results

if __name__ == "__main__":
    print("Running Prompt Lab Evaluations...\n")
    evaluate()
  
