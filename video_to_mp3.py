import os
import subprocess

video_folder = "videos"
audio_folder = "audios"

# Create audios folder if it doesn't exist
os.makedirs(audio_folder, exist_ok=True)

for file in os.listdir(video_folder):

    if file.lower().endswith(".mp4"):

        input_file = os.path.join(video_folder, file)

        # Change .mp4 to .mp3
        output_name = os.path.splitext(file)[0] + ".mp3"
        output_file = os.path.join(audio_folder, output_name)

        print(f"Converting: {file}")

        subprocess.run([
            "ffmpeg",
            "-i", input_file,
            "-vn",
            "-acodec", "libmp3lame",
            output_file
        ])

print("All videos converted successfully!")