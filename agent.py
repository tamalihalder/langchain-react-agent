from langchain_ollama import ChatOllama
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_core.tools import tool
from langgraph.prebuilt import create_react_agent
from langchain_core.messages import SystemMessage

# --- LLM ---
llm = ChatOllama(model="qwen2.5:14b", temperature=0)

# --- Tools ---
search = DuckDuckGoSearchRun()

@tool
def calculator(expression: str) -> str:
    """Evaluate a math expression. Input must be a plain numeric Python expression using only numbers and operators, like '2 + 2' or '125710000 * 0.1'. Do NOT pass function calls or variable names."""
    try:
        result = eval(expression, {"__builtins__": {}}, {})
        return str(result)
    except Exception as e:
        return f"Error: {e}"

@tool
def read_file(filepath: str) -> str:
    """Read and return the contents of a text file given its path."""
    try:
        with open(filepath, "r") as f:
            return f.read()
    except Exception as e:
        return f"Error reading file: {e}"

tools = [search, calculator, read_file]

# --- Agent ---
system_prompt = SystemMessage(content=(
    "You are a helpful assistant. Use tools one at a time and in sequence. "
    "Always wait for a tool's result before calling the next tool. "
    "Never pass function calls or variable names to the calculator — only plain numeric expressions."
))
agent = create_react_agent(llm, tools, prompt=system_prompt)

# --- Run ---
def run(query: str):
    print(f"\nQuery: {query}")
    print("-" * 50)
    for step in agent.stream({"messages": [("user", query)]}, stream_mode="values"):
        msg = step["messages"][-1]
        msg.pretty_print()

if __name__ == "__main__":
    # Try these example queries:
    run("What is the current population of Japan? Also calculate 10% of that number.")
    # run("Search for the latest news on LangChain and summarize it.")
    # run("Read the file notes.txt and summarize its contents.")
