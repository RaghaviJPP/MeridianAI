
from config.settings import settings

print("STEP 1: Configuration loaded", flush=True)
print("Model:", settings.llm_model_name, flush=True)
print("API key configured:", bool(settings.GOOGLE_API_KEY), flush=True)

from langchain_google_genai import ChatGoogleGenerativeAI

print("STEP 2: Gemini library imported", flush=True)

llm = ChatGoogleGenerativeAI(
    model=settings.llm_model_name,
    google_api_key=settings.GOOGLE_API_KEY,
)

print("STEP 3: Gemini client initialized", flush=True)

response = llm.invoke("Reply with exactly: hello")

print("STEP 4: Gemini response received", flush=True)
print("Response:", response.text, flush=True)
