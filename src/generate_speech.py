import os
from sarvamai import SarvamAI
from sarvamai.play import save

api_key = os.environ.get("SARVAM_API_KEY") or os.environ.get("SARVAM_TTS_API_KEY")
if not api_key:
    raise RuntimeError("Set SARVAM_API_KEY in the server environment first.")

client = SarvamAI(
    api_subscription_key=api_key,
    timeout=90,
)


with open("input.txt", "r", encoding="utf-8") as file:
    text = file.read().strip()

if len(text) > 500:
    raise ValueError("Text must be 500 characters or fewer, including tags.")

response = client.text_to_speech.convert(
    text=text,
    language_code="en-IN",
    model="bulbul:v4-flash",
    speaker="shubh_enhi_ads",
)

warnings = getattr(response, "warnings", None)
if warnings:
    print("Sarvam warnings:", warnings)

request_id = getattr(response, "request_id", None)
if request_id:
    print("Request ID:", request_id)

output_file = input("Output filename (for example, intro.wav): ").strip()
if not output_file.lower().endswith(".wav"):
    output_file += ".wav"

os.makedirs("audio", exist_ok=True)
output_path = os.path.join("audio", output_file)
save(response, output_path)
print(f"Saved {output_path}")
