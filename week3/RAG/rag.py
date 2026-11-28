import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key=os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API key kaha hai bhai")

client=Groq(api_key=my_api_key)
model="openai/gpt-oss-20b"


# step 1
knowledge_base={
    "age" : " The age of pratyush is 25 years",
    "net worth" : "The net worth of pratyush is 2000"
}

# step 2 retreieval
def retrieve_info(question):
    question=question.lower()
    if "age" in question:
        return knowledge_base["age"]
    elif "net worth" in question:
        return knowledge_base["net worth"]
    else:
        return None

def ask_llm(question):
    context = retrieve_info(question)

    if context is None:
        return "I don't have that information in my knowledge base."

    sys_prompt = f"""Answer in one line only.
Answer only based on this context.
Do not hallucinate.
Context: {context}"""

    messages = [
        {"role": "system", "content": sys_prompt},
        {"role": "user", "content": question}
    ]

    response = client.chat.completions.create(
        model=model,
        messages=messages
    )

    answer= response.choices[0].message.content
    return answer

question = "What is Avinash age?"
print(ask_llm(question))