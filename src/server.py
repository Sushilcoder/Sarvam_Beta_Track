import base64
import io
import json
import os
import time
import urllib.error
import urllib.request
import wave
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

from dotenv import load_dotenv
from sarvamai import SarvamAI
from sarvamai.play import save

PROJECT_ROOT = Path(__file__).resolve().parents[1]
load_dotenv(PROJECT_ROOT / ".env", override=True)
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

    def _client(self):
        key = os.environ.get("SARVAM_TTS_API_KEY")
        if not key:
            raise RuntimeError("SARVAM_TTS_API_KEY is not set in the server environment.")
        return SarvamAI(api_subscription_key=key, timeout=90)

    def _proxy_voice_agent(self, method):
        """Forward only the SDK's same-origin requests to Sarvam Voice Agents.

        The upstream host is fixed, and the Sarvam key is added here rather
        than exposed in browser code. This development server binds to localhost.
        """
        key = os.environ.get("SARVAM_VOICE_AGENT_API_KEY")
        if not key:
            self._send_json(503, {"error": "SARVAM_VOICE_AGENT_API_KEY is not set in the server environment."})
            return
        parsed = urlparse(self.path)
        prefix = "/api/sarvam"
        upstream_path = parsed.path[len(prefix):]
        # The browser SDK's default base is /api/app-runtime/; the proxy
        # forwards its remaining path without changing the SDK request shape.
        upstream_url = "https://apps.sarvam.ai/api/app-runtime" + upstream_path
        if parsed.query:
            upstream_url += "?" + parsed.query
        body = b""
        if method == "POST":
            length = int(self.headers.get("Content-Length", "0"))
            if length < 1 or length > 2 * 1024 * 1024:
                self._send_json(413, {"error": "Voice session request is empty or too large."})
                return
            body = self.rfile.read(length)
        headers = {"X-API-Key": key}
        for name in ("Accept", "Content-Type"):
            value = self.headers.get(name)
            if value:
                headers[name] = value
        request = urllib.request.Request(upstream_url, data=body or None, headers=headers, method=method)
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                response_body = response.read()
                self.send_response(response.status)
                for name in ("Content-Type", "Cache-Control", "X-Request-Id"):
                    value = response.headers.get(name)
                    if value:
                        self.send_header(name, value)
                self.send_header("Content-Length", str(len(response_body)))
                self.send_header("Cache-Control", "no-store")
                self.end_headers()
                self.wfile.write(response_body)
        except urllib.error.HTTPError as error:
            response_body = error.read()
            self.send_response(error.code)
            content_type = error.headers.get("Content-Type")
            if content_type:
                self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(response_body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(response_body)
        except (urllib.error.URLError, TimeoutError) as error:
            self._send_json(502, {"error": f"Could not reach Sarvam Voice Agents: {error}"})

    def do_GET(self):
        if urlparse(self.path).path.startswith("/api/sarvam/"):
            self._proxy_voice_agent("GET")
            return
        super().do_GET()

    def do_POST(self):
        route = urlparse(self.path).path
        if route.startswith("/api/sarvam/"):
            self._proxy_voice_agent("POST")
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if length < 1 or length > 14 * 1024 * 1024:
                self._send_json(413, {"error": "Request is empty or larger than 14 MB."})
                return
            request = json.loads(self.rfile.read(length).decode("utf-8"))
            if route == "/api/generate":
                self._generate(request)
            elif route == "/api/analyze":
                self._analyze(request)
            else:
                self._send_json(404, {"error": "Endpoint not found."})
        except Exception as error:
            self.log_error("Request failed: %s", error)
            self._send_json(500, {"error": str(error) or "Request failed."})

    def _generate(self, request):
        scenario_id = request.get("scenario")
        language_id = request.get("language", "en")
        if scenario_id not in SCENARIOS or language_id not in LANGUAGES:
            self._send_json(400, {"error": "Choose a supported scenario and language."})
            return
        client = self._client()
        spoken_text = SCENARIOS[scenario_id]
        if language_id == "hi":
            translation = client.text.translate(
                input=spoken_text,
                source_language_code="en-IN",
                target_language_code="hi-IN",
                model="mayura:v1",
                mode="modern-colloquial",
                output_script="fully-native",
            )
            spoken_text = translation.translated_text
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
        self._send_json(200, {
            "audio_url": f"/audio/{filename}?v={time.time_ns()}",
            "spoken_text": spoken_text,
            "warnings": getattr(response, "warnings", None) or [],
        })

    def _analyze(self, request):
        encoded = request.get("audio_base64", "")
        try:
            audio_bytes = base64.b64decode(encoded, validate=True)
        except Exception:
            self._send_json(400, {"error": "Audio upload could not be decoded."})
            return
        if not audio_bytes or len(audio_bytes) > 10 * 1024 * 1024:
            self._send_json(400, {"error": "Choose a non-empty WAV file under 10 MB."})
            return
        try:
            with wave.open(io.BytesIO(audio_bytes), "rb") as wav:
                duration = wav.getnframes() / float(wav.getframerate())
        except (wave.Error, EOFError, ZeroDivisionError):
            self._send_json(415, {"error": "For analysis, upload a standard WAV file."})
            return
        if duration > 30:
            self._send_json(413, {"error": "This clip is longer than 30 seconds. Choose a shorter clip."})
            return

        client = self._client()
        transcribe_args = {
            "file": io.BytesIO(audio_bytes),
            "model": "saaras:v4",
            "mode": "transcribe",
        }
        requested_language = request.get("language_code", "unknown")
        supported_languages = {"as-IN", "bn-IN", "brx-IN", "doi-IN", "en-IN", "gu-IN", "hi-IN", "kn-IN", "ks-IN", "kok-IN", "mai-IN", "ml-IN", "mni-IN", "mr-IN", "ne-IN", "od-IN", "pa-IN", "sa-IN", "sat-IN", "sd-IN", "ta-IN", "te-IN", "ur-IN"}
        if requested_language != "unknown":
            if requested_language not in supported_languages:
                self._send_json(400, {"error": "Unsupported analysis language."})
                return
            transcribe_args["language_code"] = requested_language
        transcript_response = client.speech_to_text.transcribe(**transcribe_args)
        transcript = transcript_response.transcript
        detected_language = getattr(transcript_response, "language_code", None) or "unknown"
        if not transcript.strip():
            self._send_json(422, {"error": "Saaras could not detect speech in this clip."})
            return

        analysis_text = transcript
        if detected_language not in ("en-IN", "unknown"):
            translated = client.text.translate(
                input=transcript,
                source_language_code=detected_language,
                target_language_code="en-IN",
                model="sarvam-translate:v1",
            )
            analysis_text = translated.translated_text

        completion = client.chat.completions_v2(
            model="sarvam-105b",
            messages=[
                {"role": "system", "content": "Analyze a short, fictional or submitted call transcript for common fraud warning signs. Do not claim certainty about whether fraud occurred. Do not infer whether the speaker is human or AI. Return concise plain text with the strongest clues and practical safe next steps. If there are no clear clues, say so."},
                {"role": "user", "content": "Transcript:\n" + analysis_text},
            ],
            max_tokens=350,
            temperature=0.2,
        )
        explanation = completion.choices[0].message.content or "No explanation was returned."
        decision = client.decisions.create(
            model="sarvam-prism",
            state=analysis_text,
            questions={
                "risk": {
                    "type": "choice",
                    "instructions": "How much does this call transcript resemble a scam attempt? Judge the words and requests only, not the speaker's identity.",
                    "criteria": {
                        "fraud": "The transcript contains clear signs of an attempted scam, such as deceptive identity claims, urgent payment demands, requests for OTPs or passwords, or pressure to avoid verification.",
                        "not_fraud": "The transcript contains no clear signs of an attempted scam based on the words and requests present.",
                    },
                }
            },
        )
        risk_answer = decision.answers["risk"]
        voice_code = request.get("voice_language", "en-IN")
        speech_audio_url = None
        voice_note = None
        speaker_map = {"en-IN": "aparna_en_companion", "hi-IN": "aparna_hi_customer"}
        if voice_code in speaker_map:
            spoken_explanation = explanation
            if voice_code != "en-IN":
                translated_explanation = client.text.translate(
                    input=explanation,
                    source_language_code="en-IN",
                    target_language_code=voice_code,
                    model="sarvam-translate:v1",
                )
                spoken_explanation = translated_explanation.translated_text
            tts = client.text_to_speech.convert(
                text=spoken_explanation[:500],
                language_code=voice_code,
                model="bulbul:v4-pro",
                speaker=speaker_map[voice_code],
            )
            AUDIO_DIR.mkdir(parents=True, exist_ok=True)
            filename = f"analysis_result_{int(time.time())}.wav"
            save(tts, str(AUDIO_DIR / filename))
            speech_audio_url = f"/audio/{filename}"
        else:
            voice_note = "Spoken results are currently available for English and Hindi."

        self._send_json(200, {
            "transcript": transcript,
            "detected_language": detected_language,
            "analysis_text": analysis_text,
            "explanation": explanation,
            "risk": risk_answer.choice,
            "probabilities": risk_answer.probabilities,
            "voice_origin": "unverified",
            "speech_audio_url": speech_audio_url,
            "voice_note": voice_note,
        })


def main():
    server = ThreadingHTTPServer(("127.0.0.1", 8000), FraudCallHandler)
    print("FraudCall Gym is running at http://localhost:8000/web/dist/")
    print("This development server is bound to this computer only. Press Ctrl+C to stop.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping FraudCall Gym.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
