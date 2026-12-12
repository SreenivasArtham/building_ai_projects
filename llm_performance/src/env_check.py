from dotenv import load_dotenv
import os
load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")
groq_model_name = os.getenv("MODEL_NAME")
groq_environment = os.getenv("ENVIRONMENT")

print("Groq Environment:", groq_environment)
print("Groq Model:", groq_model_name)

if groq_api_key:
    print("Groq API key loaded successfully.")
    print("Key starts with:", groq_api_key[:8] + "...")
else:
    print("Groq API key not found.")


gemini_api_key = os.getenv("GEMINI_API_KEY")
gemini_model_name = os.getenv("GEMINI_MODEL_NAME")
gemini_environment = os.getenv("GEMINI_ENVIRONMENT")

print("GEMINI Environment:", gemini_environment)
print("GEMINI Model:", gemini_model_name)

if gemini_environment:
    print("GEMINI API key loaded successfully.")
    print("Key starts with:", gemini_api_key[:8] + "...")
else:
    print("GEMINI API key not found.")