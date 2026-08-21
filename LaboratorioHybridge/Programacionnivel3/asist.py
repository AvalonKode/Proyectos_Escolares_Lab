from google import genai

client = genai.Client(api_key= "AIzaSyBc3QmWm21ejlMfSTYc5WAf-JZf5Ka5_sA")

response = client.models.generate_content(
    model="gemini-3-flash-preview",
    contents="Quien eres?",
)

print(response.text)