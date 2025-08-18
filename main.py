import sys
from rich import print as rprint
from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from llama_cpp import Llama
from contextlib import redirect_stderr

console = Console()

SYSTEM_PROMPT = "You're are helpful assistant. Be concise and accurate."

# Model file path. You can download the GGUF model files from https://huggingface.co/LiquidAI/LFM2-1.2B-GGUF
### CHANGE THIS TO THE MODEL YOU WANT TO USE ###
MODEL_GGUF_FILE = "./models/LFM2-1.2B-Q4_0.gguf"
################################################

def main():
    # Welcome panel
    console.print(Panel.fit(
        "[bold blue]🤖 LFM2 Chat Assistant[/bold blue]\n[dim]Powered by llama.cpp[/dim]",
        border_style="blue"
    ))
    
    # Loading model
    console.print(f"[yellow]⏳ Loading model:[/yellow] [dim]{MODEL_GGUF_FILE}[/dim]")
    llm = Llama(
        model_path=MODEL_GGUF_FILE,
    )
    console.print(f"[dim]💡 Use Ctrl+C to exit[/dim]")
    console.print()

    # Maintain the chat history in this variable
    history = [{"role": "system", "content": SYSTEM_PROMPT}]
    
    # System prompt panel
    system_panel = Panel(
        f"[italic]{SYSTEM_PROMPT}[/italic]",
        title="[bold cyan]🔧 System Prompt[/bold cyan]",
        border_style="cyan",
        padding=(0, 1)
    )
    console.print(system_panel)
    console.print()

    while True:
        # User input with nice formatting
        console.print("[bold blue]👤 User:[/bold blue] ", end="")
        user_prompt = input()
        
        if not user_prompt.strip():
            continue
            
        history.append({"role": "user", "content": user_prompt})
        
        # Assistant response header
        console.print("\n[bold green]🤖 Assistant:[/bold green]")
        
        # Generate content with the chat history
        output = llm.create_chat_completion(messages=history)
        generated_message = output["choices"][0]["message"]["content"]
        
        # Display response in a panel
        response_panel = Panel(
            f"[white]{generated_message}[/white]",
            border_style="green",
            padding=(0, 1)
        )
        console.print(response_panel)
        console.print()

        # Finally, push the assistant message back as part of the history.
        history.append({"role": "assistant", "content": generated_message})


if __name__ == "__main__":
    # Redirect stderr output to a file to avoid confusing the user
    with open("llamacpp.log", "w") as f:
        with redirect_stderr(f):
            try:
                main()
            except Exception as e:
                console.print(f"\n[red]❌ Error: {e}[/red]")
                sys.exit(1)
