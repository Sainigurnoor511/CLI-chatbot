import time
import sys
import os
from dotenv import load_dotenv
from together import Together
from rich.console import Console
from rich.prompt import Prompt

# Load environment variables
load_dotenv()

# Initialize API client
API_KEY = os.getenv("API_KEY")
MODEL_NAME = os.getenv("MODEL_NAME")

if not API_KEY or not MODEL_NAME:
    raise ValueError("API_KEY and MODEL_NAME must be set in .env file")

client = Together(api_key=API_KEY)
console = Console()

def type_out(text, style="bold cyan", delay=0.05):
    """Types out text character by character."""
    for char in text:
        console.print(char, style=style, end="")
        sys.stdout.flush()
        time.sleep(delay)
    console.print("")  # Ensures the cursor moves to the next line

def stream_response(response):
    """Streams the chatbot response dynamically."""
    ai_response = ""
    thinking_text = ""
    is_thinking = False
    
    for token in response:
        if hasattr(token, 'choices') and token.choices:
            delta = token.choices[0].delta
            
            if hasattr(delta, 'content') and delta.content.strip():
                text = delta.content
                
                if "<think>" in text:
                    is_thinking = True
                    thinking_text += text.replace("<think>", "").replace("</think>", "")
                elif "</think>" in text:
                    is_thinking = False
                else:
                    if is_thinking:
                        thinking_text += text
                    else:
                        ai_response += text
    
    if thinking_text:
        console.print("\n🗯️ [bold yellow]Reasoning:[/bold yellow]", style="bold yellow")
        type_out(thinking_text, style="italic yellow", delay=0.03)
        time.sleep(1)
    
    if ai_response:
        console.print("\n🤖 [bold blue]Response:[/bold blue]", style="bold blue")
        type_out(ai_response, style="bold cyan", delay=0.05)
    
    return ai_response.strip()

def chat_with_ai():
    """CLI-based chatbot loop with session reset on CTRL+D."""
    while True:
        # Start a fresh session
        console.clear()
        console.print("\n[bold magenta]Welcome to AI Chatbot![/bold magenta] Type 'exit' to quit.\n")
        messages = [  # Reset messages to default
            {"role": "system", "content": "You are an advanced AI chatbot that provides short, concise, precise, and context-aware responses. Your tone is cool, witty, and engaging while maintaining clarity and adherence to conversational etiquette. You follow strict protocol to ensure your replies are accurate, well-structured, and relevant to the user's query. Maintain a balance of humor and professionalism as needed."}
        ]

        while True:
            try:
                user_input = Prompt.ask("\n[bold green]You[/bold green]")
                
                if user_input.lower() in ["exit", "quit", "bye"]:
                    console.print("\n[bold red]Goodbye! Have a great day![/bold red] ✨")
                    return
                
                messages.append({"role": "user", "content": user_input})
                
                with console.status("🤔 [bold cyan]Thinking...[/bold cyan]"):
                    response = client.chat.completions.create(
                        model=MODEL_NAME,
                        messages=messages,
                        max_tokens=1024,
                        temperature=1.0,
                        top_p=1.0,
                        top_k=50,
                        repetition_penalty=1.28,
                        stream=True
                    )
                
                bot_response = stream_response(response)
                messages.append({"role": "assistant", "content": bot_response})

            except (EOFError, KeyboardInterrupt):  # Catch CTRL+D and CTRL+C
                console.print("\n\n[bold yellow]Session reset! Starting a new conversation...[/bold yellow] 🔄\n")
                time.sleep(1)  # Short delay before restarting
                break  # Break out of inner loop to restart the chat

if __name__ == "__main__":
    chat_with_ai()
