import json
import os
import time
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

from sarvamai import SarvamAI
from sarvamai.play import save

PROJECT_ROOT = Path(__file__).resolve().parents[1]
AUDIO_DIR = PROJECT_ROOT / "audio"
SCENARIOS = {
    "parcel": "Namaste. Your parcel is being held because a small delivery fee is pending. Pay within ten minutes using the link I am sending, or your package will be returned. Please do not call the courier office; I can resolve this now.",
    "bank": "Your bank profile will be frozen today unless you verify your KYC now. Read me the code that just arrived on your phone. Do not hang up; I will stay and help you finish.",
    "prize": "You have won a smartphone. To release it, transfer a refundable registration fee today. Do not tell anyone yet; the offer expires soon.",
}
LANGUAGES = {
    "en": {"code": "en-IN", "speaker": "aparna_en_companion"},
    "hi": {"code": "hi-IN", "speaker": "aparna_hi_customer"},
}


class FraudCallHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(PROJECT_ROOT), **kwargs)

    def _send_json(self, status, payload):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        if urlparse(self.path).path != "/api/generate":
            self._send_json(404, {"error": "Endpoint not found."})
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if length < 1 or length > 4096:
                self._send_json(400, {"error": "Invalid request size."})
                return
            request = json.loads(self.rfile.read(length).decode("utf-8"))
            scenario_id = request.get("scenario")
            language_id = request.get("language", "en")
            if scenario_id not in SCENARIOS or language_id not in LANGUAGES:
                self._send_json(400, {"error": "Choose a supported scenario and language."})
                return

            api_key = os.environ.get("SARVAM_API_KEY")
            if not api_key:
                self._send_json(500, {"error": "SARVAM_API_KEY is not set in the server terminal."})
                return

            client = SarvamAI(api_subscription_key=api_key, timeout=90)
            spoken_text = SCENARIOS[scenario_id]
            translation_request_id = None
            if language_id == "hi":
                translated = client.text.translate(
                    input=spoken_text,
                    source_language_code="en-IN",
                    target_language_code="hi-IN",
                    model="mayura:v1",
                    mode="modern-colloquial",
                    output_script="fully-native",
                )
                spoken_text = translated.translated_text
                translation_request_id = getattr(translated, "request_id", None)

            language = LANGUAGES[language_id]
            response = client.text_to_speech.convert(
                text=spoken_text,
                language_code=language["code"],
                model="bulbul:v4-pro",
                speaker=language["speaker"],
            )
            AUDIO_DIR.mkdir(parents=True, exist_ok=True)
            filename = f"{scenario_id}_{language_id}.wav"
            save(response, str(AUDIO_DIR / filename))
            warnings = getattr(response, "warnings", None)
            self._send_json(200, {
                "audio_url": f"/audio/{filename}?v={time.time_ns()}",
                "spoken_text": spoken_text,
                "warnings": warnings or [],
                "translation_request_id": translation_request_id,
                "tts_request_id": getattr(response, "request_id", None),
            })
        except Exception as error:
            self.log_error("Sarvam generation request failed: %s", error)
            status_code = getattr(error, "status_code", None)
            if status_code == 422:
                message = "Sarvam rejected the request. Check Pro access, voice, language, and text length."
            elif status_code == 403:
                message = "Sarvam rejected the API key. Check SARVAM_API_KEY in this terminal."
            elif status_code == 429:
                message = "Sarvam is rate-limiting requests. Wait briefly and try again."
            else:
                message = "Sarvam could not generate this clip. Check the terminal for the error details."
            self._send_json(502, {"error": message, "status_code": status_code})


def main():
    server = ThreadingHTTPServer(("127.0.0.1", 8000), FraudCallHandler)
    print("FraudCall Gym is running at http://localhost:8000/web/")
    print("This development server is bound to this computer only. Press Ctrl+C to stop.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping FraudCall Gym.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
