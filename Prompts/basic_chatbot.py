from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from dotenv import load_dotenv

load_dotenv()
model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")
chat_history = [
    SystemMessage(content='You are a Helpful AI Assistant')
]
while True:
    user_prompt = input("You: ")
    chat_history.append(HumanMessage(content = user_prompt))
    if user_prompt.lower() == 'exit':
        break
    result = model.invoke(chat_history)
    chat_history.append(AIMessage(content=result.content))
    print("Chatbot: ", result.content[0]["text"])

print(chat_history)