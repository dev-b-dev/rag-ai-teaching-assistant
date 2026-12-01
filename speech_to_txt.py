import whisper
import json

model = whisper.load_model("large-v2")

result = model.transcribe(
    audio="audios/output.mp3",
    language="en",
    task="transcribe",
    word_timestamps=False
)

for segment in result["segments"]:
    print("START:", segment["start"])
    print("END:", segment["end"])
    print("TEXT:", segment["text"])
    print("--------------------")

with open("output.json", "w") as f:
    json.dump(result["segments"], f, indent=4, ensure_ascii=False)