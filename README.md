# lfm-llamacpp-py

A simple Python example to run [LFM2]((https://huggingface.co/LiquidAI/lfm2-686d721927015b2ad73eaa38) with 
[llama.cpp](https://github.com/ggerganov/llama.cpp) using the [`llama-cpp-python`](https://github.com/abetlen/llama-cpp-python) bindings.  
This script demonstrates how to create a chat loop with system prompts and persistent conversation history.


## 📦 Installation

Clone this repo and install the dependencies:

```bash
git clone https://github.com/Liquid4All/lfm-llamacpp-py.git
cd lfm-llamacpp-py
````

---

## 📁 Model Setup

Download a suitable GGUF model from the [LFM2 1.2B GGUF HuggingFace repo](https://huggingface.co/LiquidAI/LFM2-1.2B-GGUF) and place it in the `./models/` directory:

Example:

```
models/
└── LFM2-1.2B-Q4_0.gguf
```

---

## 🧠 Usage

Run the chat script:

```bash
uv run main.py
```

Example interaction:

```
$ uv run main.py                                                                                                                                                                        ✱
Model loaded: ./models/LFM2-1.2B-Q4_0.gguf
Use Ctrl+C to exit.

System: You're are helpful assistant. Be concise and accurate.
User: How many planets are there in the solar system?
Assistant: There are eight planets in the solar system: Mercury, Venus, Earth, Mars, Jupiter, Saturn, Uranus, and Neptune.
User: What about Pluto?
Assistant: Pluto was reclassified as a dwarf planet by the International Astronomical Union in 2006. However, some still consider it a planet.
User: What is the capital of France?
Assistant: The capital of France is Paris.
```

* Use **Ctrl+C** to exit
* Stderr logs from llama.cpp are saved to `llamacpp.log`

---

## 📝 Configuration

You can modify the default system prompt by editing this line in `main.py`:

```python
SYSTEM_PROMPT = "You're a helpful assistant. Be concise and accurate."
```

To use a different model file, update the `MODEL_FILE` path accordingly.

---
