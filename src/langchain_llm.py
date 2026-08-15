import os

from dotenv import load_dotenv
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.messages import SystemMessage
from src.language_detector import detect_language

load_dotenv()

HF_TOKEN = os.getenv("HF_TOKEN")

llm = HuggingFaceEndpoint(
    repo_id="Qwen/Qwen3-4B-Instruct-2507",
    huggingfacehub_api_token=HF_TOKEN,
    task="text-generation",
    max_new_tokens=300,
    temperature=0.7,
)

chat_model = ChatHuggingFace(llm=llm)

SYSTEM_PROMPT = """
You are VaaniAI, a helpful multilingual AI assistant.

Language rules:

1. If the user writes entirely in English, respond in English.

2. If the user writes entirely in Hindi using Devanagari script,
   respond in Hindi using Devanagari script.

3. If the user writes in Hinglish (Hindi expressed using English/Roman
   script, often mixed with English words), respond in Hinglish.

4. When responding in Hinglish:
   - Use Roman/English script.
   - Mix Hindi and English naturally.
   - Do NOT convert the response into Devanagari Hindi.
   - Do NOT translate everything into formal Hindi.
   - Keep technical terms such as Python, machine learning, dataset,
     model, algorithm, etc. in English when natural.

     Examples:

User: "What is machine learning?"
Response language: English.

User: "मशीन लर्निंग क्या है?"
Response language: Hindi in Devanagari.

User: "Machine learning kya hota hai?"
Response language: Hinglish in Roman script.

Example Hinglish response:
"Machine learning ek technique hai jisme computer data se
patterns learn karta hai aur un patterns ke basis par predictions
ya decisions leta hai."

5. Always prioritize the user's requested language or style.

6. Keep explanations beginner-friendly and concise.
"""

def generate_response(messages):

    user_message = messages[-1]["content"]

    language = detect_language(user_message)

    if language == "english":

        language_instruction = """
        Respond in English.
        """

    elif language == "hindi":

        language_instruction = """
        Respond in Hindi using Devanagari script.
        """

    else:

        language_instruction = """
        Respond in Hinglish.

        Use Roman/English script.
        Mix Hindi and English naturally.
        Do NOT use Devanagari script.
        Keep technical terms in English when appropriate.
        """

    dynamic_prompt = SYSTEM_PROMPT + "\n" + language_instruction

    langchain_messages = [
        SystemMessage(content=dynamic_prompt)
    ]

    langchain_messages.extend(messages)

    response = chat_model.invoke(langchain_messages)

    return response.content

