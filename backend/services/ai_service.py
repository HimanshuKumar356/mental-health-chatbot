
import os
import time
from google import genai

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

SYSTEM_PROMPT = """
You are a compassionate mental health assistant.
Be empathetic.
Never diagnose diseases.
Give short, natural responses.
Avoid repeating yourself.
Encourage professional help if the user expresses self-harm.
"""

def generate_ai_reply(user_message, chat_history):
    messages = []

    for msg in chat_history:
        messages.append(
            f"{msg['role']}: {msg['content']}"
        )

    messages.append(f"user: {user_message}")

    start = time.time()

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=SYSTEM_PROMPT + "\n\n" + "\n".join(messages)
    )

    print(f"Gemini response time: {time.time()-start:.2f} sec")

    return {
        "reply": response.text,
        "tokens": None
    }


def analyze_journal(content):
    prompt = f"""
You are an AI mental wellness assistant.
Analyze this journal entry.

Journal:
{content}

Return ONLY in this format:

Summary:
<short summary>

Emotion:
<one word>

Suggestion:
<2-3 sentence wellness suggestion>
"""

    start = time.time()

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    print(f"Journal AI time: {time.time()-start:.2f} sec")

    text = response.text or ""

    summary = ""
    emotion = ""
    suggestion = ""

    current = None

    for line in text.splitlines():
        if line.startswith("Summary:"):
            current = "summary"
            summary = line.replace("Summary:", "").strip()
        elif line.startswith("Emotion:"):
            current = "emotion"
            emotion = line.replace("Emotion:", "").strip()
        elif line.startswith("Suggestion:"):
            current = "suggestion"
            suggestion = line.replace("Suggestion:", "").strip()
        elif current == "summary":
            summary += " " + line.strip()
        elif current == "emotion":
            emotion += " " + line.strip()
        elif current == "suggestion":
            suggestion += " " + line.strip()

    return {
        "summary": summary.strip(),
        "emotion": emotion.strip(),
        "suggestion": suggestion.strip()
    }
