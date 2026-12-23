from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini")

prompts = [
    "Give me a one-line definition of an API.",
    "Explain the difference between a list and a tuple in Python in 3 bullet points.",
    "Write a detailed step-by-step guide on how a beginner can build and deploy a simple REST API, including architecture, error handling, and testing best practices.",
]

for i, p in enumerate(prompts, start=1):
    print(f"\n--- Prompt {i} ---")
    response = llm.invoke(p)
    print(response.content)