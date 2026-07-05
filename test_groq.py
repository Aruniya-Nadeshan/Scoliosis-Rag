import os
from dotenv import load_dotenv
from groq import Groq

# Load environment variables from .env
load_dotenv()

# Initialize the Groq client
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

try:
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": "Say 'System online!' in one sentence."}]
    )
    print("\n✅ Success! Groq responded:")
    print(response.choices[0].message.content)
except Exception as e:
    print(print("\n❌ Error running the test script:"))
    print(e)