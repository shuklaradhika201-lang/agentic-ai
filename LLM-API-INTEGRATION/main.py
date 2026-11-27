from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

api_key=os.getenv("GEMINI_API_KEY")

# client = genai.Client(
#     api_key=os.getenv("GEMINI_API_KEY")
# )

# for model in client.models.list():
#     if "generateContent" in model.supported_actions:
#         print(model.name)

# client.close()

if not api_key:
    print("API key not found !")
    exit()


print("connecting to Gemini...")
client=genai.Client(api_key=api_key)
prompt=input("enter your promtp: ")

print("\nsending request to gemini")

try:
    response=client.models.generate_content(
        model="gemini-3.6-flash",
        contents=prompt,
        config={
            "http_options": {
                "timeout": 20000
            }
        }
    )
    print("\nResponse received !")
    print(response.text)

except Exception as e:
    print("\nSomething Went Wrong")
    print(e)

finally:
    client.close()