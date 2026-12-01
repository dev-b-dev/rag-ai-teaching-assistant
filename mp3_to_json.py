import whisper
import json

model = whisper.load_model("large-v2")

result = model.transcribe(
    audio="audios/output.mp3",
    language="hi",
    task="translate",
    word_timestamps=False
)

all_chunks = []

for segment in result["segments"]:

    chunk = {
        "audio_file": "v10.mp3",
        "start": segment["start"],
        "end": segment["end"],
        "text": segment["text"]
    }

    all_chunks.append(chunk)

    print("START:", segment["start"])
    print("END:", segment["end"])
    print("TEXT:", segment["text"])
    print("--------------------")

with open("output.json", "w") as f:
    json.dump(all_chunks, f, indent=4, ensure_ascii=False)

print("\nTranscription saved to output.json")