from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()
model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

while True:
    user_prompt = input("You: ")
    if user_prompt.lower() == 'exit':
        break
    result = model.invoke(user_prompt)
    print("Chatbot: ", result.content[0]["text"])