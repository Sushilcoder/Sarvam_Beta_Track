# 1. Install
# macOS: brew install portaudio   ·   Ubuntu: apt-get install portaudio19-dev
# pip install "sarvam-conv-ai-sdk[all]"

# 2. talk-to-agent.py
import asyncio
from pydantic import SecretStr
from sarvam_conv_ai_sdk import (
    AsyncSamvaadAgent, AsyncDefaultAudioInterface,
    InteractionConfig, InteractionType,
)

async def main():
    config = InteractionConfig(
        org_id="01a2a1e1-c040-7f99-ad5b-42afcdd38478",
        workspace_id="01a2a1e1-c045-7732-b599-90fbf83be94c",
        app_id="Conversatio-261c30ca-987c",
        user_identifier="demo_user",
        interaction_type=InteractionType.CALL,
        sample_rate=16000,
        agent_variables={"call_summary": "<call_summary>", "user_name": "Guest"},
    )
    agent = AsyncSamvaadAgent(
    api_key=SecretStr("SARVAM_API_KEY"),
        config=config,
        audio_interface=AsyncDefaultAudioInterface(input_sample_rate=16000),
    )
    await agent.start()
    await agent.wait_for_disconnect()

asyncio.run(main())