from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()
model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")
chat_history = []
while True:
    user_prompt = input("You: ")
    chat_history.append(user_prompt)
    if user_prompt.lower() == 'exit':
        break
    result = model.invoke(chat_history)
    chat_history.append(result)
    print("Chatbot: ", result.content[0]["text"])
