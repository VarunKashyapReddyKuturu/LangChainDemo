# LangChain Course: Learning Notes

My notes and code from working through a LangChain course. Each module has its own folder.

| Module | Folder | What it covers |
|---|---|---|
| Hello world | `hello_world/` | Project setup |
| Prompt fundamentals | `prompt_fundamentals/` | Prompt templates and chains with an OpenAI model |
| Ollama open models | `ollama_open_models/` | The same chain with an open-weights model running locally |

## Running a module

Install the packages:

```bash
uv sync
```

Run a module from the project root:

```bash
uv run prompt_fundamentals/main.py
uv run ollama_open_models/ollama_open_models.py
```

- **Prompt fundamentals** needs an `OPENAI_API_KEY` in a `.env` file.
- **Ollama open models** needs Ollama running and the model downloaded: `ollama pull qwen3.8:27b`.

## Prompt fundamentals

**What I learned**

- A prompt template is reusable text with blanks. Filling in the blanks creates the input for the model.
- In my example, the template asks for a short summary and two interesting facts. The `{information}` blank is filled with text about a cricketer.
- `input_variables` names the blank. `invoke` passes the actual text at run time.
- Keeping the information separate from the question means I can reuse the same template for another person.
- The chain, `prompt | llm`, passes the filled-in prompt to the model.
- The response is a message object, and `response.content` is the text of the answer.

**What tripped me up**

- I set `temperature=0` without knowing why, and the model rejected it because it only accepts the default value. Temperature controls how much the answers vary. Removing it fixed the error.

**Where I could use this**

- A real estate assistant: take a property listing, find related YouTube videos using tool calls, and summarize everything on a web page.

## Ollama open models

**What I learned**

- Ollama runs the model on my machine. The `langchain-ollama` package lets my Python code talk to it.
- The prompt template and chain stay the same as with OpenAI. Only the model line changes, from `ChatOpenAI` to `ChatOllama`.

**What tripped me up**

- My code ran even though `langchain-ollama` was not in `pyproject.toml`, because it was already installed in my `.venv`. Anyone else downloading the project would have got an error. `uv add langchain-ollama` fixed it.

**Where I could use this**

- A business that doesn't want to share its data with a third-party provider can run an open-weights model on its own machines. It gets similar capabilities, and the data stays under its control. Example: a hospital summarizing patient notes.

## Project idea: cost-saving model router

Use a cheaper self-hosted model for everyday work, and pay for a stronger model only when it's needed.

- **Route by difficulty:** an open-weights model such as Qwen, hosted on the business's own cloud, handles everyday tasks. Known complex tasks go straight to a stronger paid model such as Opus.
- **Write tests first (TDD):** Qwen writes the unit tests, a developer reviews them, then Qwen writes code until they pass. This catches more mistakes early, and repeated failures are a signal to send the task to Opus.
- **Don't have Opus check everything:** it would cost too much for simple work. For boilerplate, the developer already knows what the output should look like, and for small bugs, a test can confirm the fix. Save Opus for work where mistakes are expensive or hard to spot, such as security or large changes.
- **Measure it:** track how often Qwen's answer is good enough, the answer quality, and the total cost including hosting.
- **Protect private data:** keep sensitive tasks on the self-hosted model only.
