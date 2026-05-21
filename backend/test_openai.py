from dotenv import load_dotenv
from langchain_groq import ChatGroq
import os

try:

    load_dotenv()

    api_key = os.getenv("GROQ_API_KEY")

    print("GROQ KEY FOUND :", bool(api_key))

    llm = ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0
    )

    response = llm.invoke("Bonjour")

    print("\nRESPONSE :")
    print(response.content)

except Exception as e:
    print("\nERROR :")
    print(e)