from dotenv import load_dotenv
import os

load_dotenv()

# Groq
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = "llama-3.3-70b-versatile"

# Supabase
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_ANON_KEY = os.getenv("SUPABASE_ANON_KEY")

# App
APP_NAME = "GenoTek Hiring Agent"
MAX_INTERVIEW_ROUNDS = 3
BATCH_SIZE = 10