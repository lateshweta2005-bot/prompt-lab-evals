# prompt-lab-evals
Compares Zero-Shot vs Few-Shot vs Chain-of-Thought prompting with tool-use and automatic evaluation

## What it does
- **Prompt Frameworks:** Zero-Shot, Few-Shot, Chain-of-Thought (CoT)
- **Context Engineering:** System prompt + few-shot examples + step-by-step instruction
- **Tools Integration:** Safe calculator tool that the LLM can call for arithmetic
- **Evaluations:** Runs 10 questions per technique and reports accuracy %

## Tech
- Python
- Works in mock mode without an API key
- Optional real LLM: Google Gemini via `GEMINI_API_KEY`

## How to run
```bash
python main.py
