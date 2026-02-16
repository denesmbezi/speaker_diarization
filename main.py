import assemblyai as aai
from dotenv import load_dotenv
import os
load_dotenv()
aai.settings.api_key = os.getenv("ASSEMBLYAI_API_KEY")

# audio_file = "./local_file.mp3"
# audio_file = "https://assembly.ai/wildfires.mp3"
audio_file = "/home/denes/Downloads/mahojiano.mp3"
# audio_file = "/home/denes/tts_audio.wav"


# Uses universal-3-pro for en, es, de, fr, it, pt. Else uses universal-2 for support across all other languages
config = aai.TranscriptionConfig(speech_models=["universal-3-pro", "universal-2"], language_detection=True, speaker_labels= True)

transcript = aai.Transcriber(config=config).transcribe(audio_file)

if transcript.status == "error":
  raise RuntimeError(f"Transcription failed: {transcript.error}")


# print(transcript.text)
# print(transcript.speaker)
for utterance in transcript.utterances:
    print(f"{utterance.speaker}: {utterance.text}")