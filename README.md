# Video Transcription with Whisper

A minimal Python script that transcribes the speech from an audio or video file into text using OpenAI's Whisper speech recognition model.

## Requirements

* Python 3
* OpenAI Whisper
* FFmpeg

Install Whisper:

```bash
pip install openai-whisper
```

FFmpeg must also be installed and available in your system PATH.

## Usage

1. Place your audio or video file in the project folder, for example `Song.mp4`.
2. Run the script:

```bash
python transcribe.py
```

3. The transcribed text will be printed in the terminal.

## Code

```python
import whisper

model = whisper.load_model("base")

result = model.transcribe("Song.mp4")

print(result["text"])
```

## Notes

* Uses Whisper's **base** model for transcription.
* Supports common audio and video formats, including MP4.
* FFmpeg is required for processing audio and video files.
* The input file name (`Song.mp4`) is hardcoded. Edit the script to use a different file.
* The transcription is printed directly to the terminal and is not automatically saved to a text file.
* Larger Whisper models can provide better accuracy but require more system resources.

## Author

**Muneeb Bin Anjum**

* Github: [@MuneeebbinAnjum](https://github.com/MuneeebbinAnjum)
