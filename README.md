# CLI Chatbot

A sleek command-line AI chatbot powered by Together API and DeepSeek model.

## Features

- **Real-time streaming responses** with dynamic typing effect
- **Reasoning display** - shows AI's thinking process
- **Rich terminal UI** - colorful, formatted output with emojis
- **Conversational memory** - maintains context within a session

## Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Environment

Create a `.env` file in the project root with your Together API credentials:

```
API_KEY=your_together_api_key_here
MODEL_NAME=deepseek-ai/DeepSeek-R1-Distill-Llama-70B-free
```

Get your API key from [Together AI](https://www.together.ai/)

## Usage

Run the chatbot (pick one):

```bash
python cli-bot-v1.1.py
```

```bash
python cli-bot-v1.2.py
```

Then start chatting! Type `exit`, `quit`, or `bye` to leave.

## Example

```
Welcome to AI Chatbot! Type 'exit' to quit.

You: What is the capital of France?

🤖 Reasoning: The user is asking about the capital of France...

🤖 Response: The capital of France is Paris, one of Europe's most iconic cities!
```

## Files

- `cli-bot-v1.1.py` - Main chatbot application
- `cli-bot-v1.2.py` - Alternative version (auto-resets session on CTRL+D/CTRL+C)
- `.env` - API credentials (create this file)
- `requirements.txt` - Python dependencies
