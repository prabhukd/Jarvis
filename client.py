from google import genai

client = genai.Client(api_key="AIzaSyB7djZBKsxRqn6nIanmSyqwAuRp3f5cl6o")

response = client.models.generate_content(
    model="gemini-2.0-flash", contents="What is the meaning of gen AI"
)
print(response.text)