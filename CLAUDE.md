# CS-301R — AI Programming Course

Repository for Wesley Mangum's CS-301R coursework. Each unit lives in its own subdirectory.

## Repository Layout

```
CS-301R/
├── wesley-mangum-unit0/        # Unit 0 assignment
│   └── assgn1.py               # OpenAI + Gradio intro assignment
├── wesley-mangum-unit1/        # Unit 1: Prompt Engineering
│   ├── single_response.py      # Single API call demo
│   ├── single_response_groq.py # Same demo using Groq API
│   ├── various_prompts.py      # Run all prompts against all inputs
│   ├── usage.py                # Token usage + cost tracking helpers
│   ├── responses.txt           # Saved response output
│   ├── prompts/                # System/user prompt text files
│   └── things_to_act_on/       # Input texts (e.g. scripture verses)
└── unit1-prompt-engineering-lecture1a-intro-to-completion-class_material/
    ├── chat_completion.py
    ├── text_processor.py
    ├── response.py
    ├── usage.py
    ├── sports-articles.yaml
    └── *-instructions.md       # Assignment instruction files
```

## Setup

Requires Python 3 with the following packages:

```bash
pip install openai groq gradio
```

Set API keys as environment variables before running:

```bash
export OPENAI_API_KEY="sk-..."
export GROQ_API_KEY="gsk_..."   # optional, for Groq scripts
```

## Running Scripts

All scripts must be run from the **repo root** (`CS-301R/`), not from inside a unit directory, because file paths are relative to the root.

```bash
# Single API response (OpenAI)
python wesley-mangum-unit1/single_response.py

# Single API response (Groq — faster, cheaper)
python wesley-mangum-unit1/single_response_groq.py

# Run every prompt against every input text
python wesley-mangum-unit1/various_prompts.py
```

## Models

| Model | Provider | Notes |
|---|---|---|
| `gpt-5-nano` | OpenAI | Default — cheap, fast |
| `gpt-5.2` | OpenAI | More capable, higher cost |
| `gpt-oss-20b` | Groq | Open-source, very low latency (~0.2 s) |

Pricing constants and token-cost helpers live in `wesley-mangum-unit1/usage.py`.

## Adding a New Prompt

1. Add a `.txt` file to `wesley-mangum-unit1/prompts/`.
2. `various_prompts.py` picks it up automatically on the next run.

## Adding New Input Texts

1. Add a `.txt` file to `wesley-mangum-unit1/things_to_act_on/`.
2. `various_prompts.py` picks it up automatically on the next run.
