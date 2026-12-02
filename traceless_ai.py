
import ollama

model = "llama3.2:3b"

score = 50
risk = "Medium"
exposure = "A simulated record indicates possible password exposure"

prompt = f"""
You are the TraceLess AI Security Assistant.

Explain this security result in simple words.
Digital Exposure Score: {score}/100
Risk Level: {risk}
Exposure Information: {exposure}

Give:
Answer in 3-4 short bullet points.
Use simple English.
Keep the entire response under 60 words.
Avoid long explanations.

Important: Do not claim this is a verified real breach.
"""

response = ollama.chat(
    model=model,
    messages=[
        {"role": "user","content": prompt}
    ]
)

print("TraceLess AI Security Assistant")
print(response["message"]["content"])
