# Speaker Diarization with AssemblyAI

A Python project for transcribing audio files with speaker diarization using AssemblyAI's Universal-3 Pro model.

## Overview

This project demonstrates how to use AssemblyAI's speech-to-text API with speaker labels to transcribe audio files and identify different speakers in the conversation.

## Features

- **Speaker Diarization**: Identifies and labels different speakers in the audio
- **Multi-language Support**: Automatic language detection across multiple languages
- **Universal-3 Pro Model**: Uses AssemblyAI's latest speech recognition model

## Prerequisites

- Python 3.7+
- AssemblyAI API key

## Installation

1. Clone or download this repository

2. Install the required package:
```bash
pip install assemblyai
```

3. Set up your API key:
   - Get your API key from [AssemblyAI Dashboard](https://dashboard.assemblyai.com/)
   - Update the `api_key` in `main.py` or use environment variables

## Usage

### Basic Usage

Run the transcription with speaker diarization:

```bash
python main.py
```

### Configuration

You can customize the transcription by modifying the `config` object in [`main.py`](main.py:46):

```python
config = aai.TranscriptionConfig(
    speech_models=["universal-3-pro", "universal-2"],
    language_detection=True,
    speaker_labels=True
)
```

#### Available Options:

- `speech_models`: Choose between "universal-3-pro" (best for en, es, de, fr, it, pt) or "universal-2" (supports more languages)
- `language_detection`: Set to `True` for automatic language detection
- `speaker_labels`: Set to `True` to enable speaker diarization

### Using Your Own Audio

Replace the audio file path in [`main.py`](main.py:41):

```python
audio_file = "path/to/your/audio.mp3"
```

Supported audio formats: MP3, WAV, M4A, and more.

## Project Structure

```
speaker_diarization_assemblyai/
├── main.py          # Main transcription script
├── .env             # Environment variables (API key)
└── README.md        # This file
```

## Example Output

```
Speaker A: Hello, how can I help you today?
Speaker B: I have a question about my account.
Speaker A: Sure, I'd be happy to help with that.
```

## Troubleshooting

- **API Key Error**: Make sure your API key is correctly set in `main.py`
- **File Not Found**: Ensure the audio file path is correct
- **Transcription Error**: Check that the audio file is valid and not corrupted

## License

This project is for educational purposes.

## Resources

- [AssemblyAI Documentation](https://www.assemblyai.com/docs)
- [AssemblyAI API Reference](https://assemblyai.com/docs/api)
- [Universal-3 Pro Model](https://www.assemblyai.com/blog/universal-3)
