import anthropic

client = anthropic.Anthropic()

response = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=1000,
    messages = [
        {"role": "user", "content": "Say hi"}
    ],
)

for block in response.content:
    if block.type == "text":
        print(block.text)
