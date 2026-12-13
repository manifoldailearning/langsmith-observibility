import os
from dotenv import load_dotenv
from openai import OpenAI
from langchain_openai import ChatOpenAI
from langsmith.wrappers import wrap_openai

load_dotenv()

#client = OpenAI()
wrapped_client = wrap_openai(OpenAI())
response = wrapped_client.chat.completions.create(
    model=os.getenv("OPENAI_MODEL"),
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "What is Multi Factor Authentication?"}
    ]
)

print(response.choices[0].message.content)

llm_langchain = ChatOpenAI(model=os.getenv("OPENAI_MODEL"))
response_langchain = llm_langchain.invoke("What is Multi Factor Authentication?")
print(response_langchain.content)

# flush() call ensures that all traces are sent to LangSmith
wrapped_client.flush()