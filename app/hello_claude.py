from dotenv import load_dotenv
import anthropic

load_dotenv()  # liest .env → ANTHROPIC_API_KEY wird Umgebungsvariable

client = anthropic.Anthropic()  # findet den Key automatisch in der Umgebung

response = client.messages.create(
    model="claude-opus-5-5",
    max_tokens=1000,
    messages=[
        {"role": "user", "content": "Erkläre in einem Satz, was ein API-Key ist."}
    ],
)

for block in response.content:
    if block.type == "text":
        print(block.text)

print("---")
print("Tokens rein:", response.usage.input_tokens)
print("Tokens raus:", response.usage.output_tokens)