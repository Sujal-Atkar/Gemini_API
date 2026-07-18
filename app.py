from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client(
    api_key= os.getenv("Gemini Api Key")
)

resp = ""
while resp != "End":
    
    response = client.models.generate_content(
        model="gemini-3.1-flash-lite",
        contents = input("Client : ")
    )
    resp = response.text
    print("Gemini : ",resp)

print("END")

