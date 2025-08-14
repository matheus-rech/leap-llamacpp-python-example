import sys
from rich import print as rprint
from llama_cpp import Llama
from contextlib import redirect_stderr

SYSTEM_PROMPT = "You're are helpful assistant. Be concise and accurate."

# Model file path. You can download the GGUF model files from
# https://huggingface.co/LiquidAI/LFM2-1.2B-GGUF
MODEL_FILE = "./models/LFM2-1.2B-Q4_0.gguf"


def main():
    llm = Llama(
        model_path="./models/LFM2-1.2B-Q4_0.gguf",
    )
    rprint(f"Model loaded: [italic]{MODEL_FILE}[/italic]")
    rprint("Use Ctrl+C to exit.")
    rprint("")

    # Maintain the chat history in this variable
    history = [{"role": "system", "content": SYSTEM_PROMPT}]
    rprint(f"[cyan][bold]System:[/bold] [italic]{SYSTEM_PROMPT}[/italic][/cyan]")

    while True:
        # Obtain input from the user
        rprint("[bold]User:[/bold] ", end="")
        user_prompt = input()
        history.append({"role": "user", "content": user_prompt})
        rprint("[green][bold]Assistant:[/bold] [/green]", end="")

        # Generate content with the chat history
        output = llm.create_chat_completion(messages=history)
        generated_message = output["choices"][0]["message"]["content"]
        rprint(f"[green]{generated_message}[/green]")

        # Finally, push the assistant message back as part of the history.
        history.append({"role": "assistant", "content": generated_message})


if __name__ == "__main__":
    # Redirect stderr output to a file to avoid confusing the user
    with open("llamacpp.log", "w") as f:
        with redirect_stderr(f):
            main()
