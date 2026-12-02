
import base64
import os
from openai import OpenAI


def analyze_space(image_bytes: bytes, room_type: str, direction: str, property_stage: str, concern: str) -> str:
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY is missing. Set it in your environment before starting Streamlit.")

    client = OpenAI(api_key=api_key)
    encoded = base64.b64encode(image_bytes).decode("utf-8")

    instructions = f"""You are Vastu AI, an assistant that offers careful, respectful information about traditional Vastu frameworks.
Analyze the uploaded image and the user's details.

User details:
- Space type: {room_type}
- Direction/orientation provided by user: {direction}
- Property stage: {property_stage}
- User's question/concern: {concern or 'None provided'}

Produce a readable report with these headings:
1. Visible observations (describe only features reasonably visible; note uncertainties)
2. Traditional Vastu interpretation (explicitly label it as traditional belief, not scientific fact)
3. Suggested adjustments (prioritize low-cost, practical, reversible ideas; do not recommend structural changes)
4. What additional information would improve the analysis
5. Limitations

Important safeguards:
- Never infer compass directions, dimensions, hidden structures, or exact room positions from a photograph unless supplied.
- If this is a floor plan, state which details are uncertain and ask for a marked north direction if absent.
- Do not claim or imply Vastu changes will cure illness, resolve mental-health issues, guarantee wealth, or prevent misfortune.
- Do not advise structural, electrical, plumbing, fire-safety, or other hazardous modifications. Suggest consulting a qualified professional for those.
- Be calm, non-alarmist, nonjudgmental, and concise. Do not create fear or urgency.
"""

    response = client.responses.create(
        model="gpt-6-luna",
        input=[{
            "role": "user",
            "content": [
                {"type": "input_text", "text": instructions},
                {"type": "input_image", "image_url": f"data:image/jpeg;base64,{encoded}"}
            ]
        }]
    )
    return response.output_text
