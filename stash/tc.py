# test claude

from anthropic import Anthropic

client = Anthropic()

system_prompt="You are a concise assistant"
user_prompt="What is 1 + 1"

message = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=128,
    system=system_prompt,
    messages=[{"role": "user", "content": user_prompt}],
)

for block in message.content:
    if block.type == "text":
        print("Output:", block.text)

usage = message.usage
print("Usage:", usage)
print(f"Total tokens: {usage.input_tokens + usage.output_tokens}")

# hello world uses 28 tokens