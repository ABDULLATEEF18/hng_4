
import os
import openai
import google.generativeai as genai

openai.api_key = os.getenv("OPENAI_API_KEY")

from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

# Configure your API key
genai.configure(api_key=api_key)

# Create a model instance
model = genai.GenerativeModel("gemini-2.5-flash")


def process_user_message(message):
    # A simple command-based logic
    message = message.lower().strip()
    
    if message.startswith("help"):
        return (
            "👋 I’m your AI agent. Try commands like:\n"
            "- explain: <concept>\n"
            "- summarize: <text>\n"
            "- joke\n"
        )
    
    elif message.startswith("joke"):
        return "😂 Why do programmers hate nature? — It has too many bugs!"
    
    elif message.startswith("summarize:"):
        text = message.replace("summarize:", "").strip()
        return f"📘 Summary: {text[:50]}... (pretend summary here)"
    
    elif message.startswith("explain:"):
        topic = message.replace("explain:", "").strip()
        if not topic:
            return "Please provide a topic to explain!"
        #response = model.generate_content("hello how are you doing")

        try:
            response = model.generate_content(topic)
            
            # return response.
            return response.text.strip()

        except Exception as e:
            print(e)
            return "⚠️ Couldn’t reach OpenAI API."
    
    else:
        return "🤖 I didn’t understand that. Try ‘help’ for available commands."
