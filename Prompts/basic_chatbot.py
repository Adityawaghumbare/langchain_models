
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

chat_history = [
    SystemMessage(content="You are a helpful AI assistant.")
]

while True:
    user_prompt = input("You: ")

    if user_prompt.lower() == "exit":
        break

    chat_history.append(HumanMessage(content=user_prompt))

    result = model.invoke(chat_history)

    chat_history.append(result)

    print("Chatbot:", result.content)

print(chat_history)