import sys
import os
import yt_dlp
from pydub import AudioSegment


# arguments validation
def validate_inputs():
    if len(sys.argv) != 5:
        print("Usage: python <file>.py <SingerName> <NumberOfVideos> <AudioDuration> <OutputFileName>")
        sys.exit(1)

    singer = sys.argv[1]
    num_videos = int(sys.argv[2])
    duration = int(sys.argv[3])
    output_file = sys.argv[4]

    if num_videos <= 10:
        print("Number of videos must be greater than 10")
        sys.exit(1)

    if duration <= 20:
        print("Audio duration must be greater than 20 seconds")
        sys.exit(1)

    return singer, num_videos, duration, output_file


# downloading videos 
def download_videos(singer, num):
    os.makedirs("downloads", exist_ok=True)

    search_query = f"ytsearch{num}:{singer} songs"

    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': 'downloads/%(title)s.%(ext)s',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
        }],
        'quiet': True
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([search_query])


# cutting first y seconds
def cut_audio_files(duration):
    trimmed_files = []

    for file in os.listdir("downloads"):
        if file.endswith(".mp3"):
            path = os.path.join("downloads", file)
            audio = AudioSegment.from_mp3(path)

            trimmed = audio[:duration * 1000]

            new_path = os.path.join("downloads", "cut_" + file)
            trimmed.export(new_path, format="mp3")

            trimmed_files.append(new_path)

    return trimmed_files


# merging all cutted audios 
def merge_audios(files, output_file):
    os.makedirs("output", exist_ok=True)

    combined = AudioSegment.empty()

    for file in files:
        audio = AudioSegment.from_mp3(file)
        combined += audio

    final_path = os.path.join("output", output_file)
    combined.export(final_path, format="mp3")

    print("Mashup created successfully at:", final_path)


# main execution 
if __name__ == "__main__":
    try:
        singer, num_videos, duration, output_file = validate_inputs()
        download_videos(singer, num_videos)
        files = cut_audio_files(duration)
        merge_audios(files, output_file)

    except Exception as e:
        print("Error occurred:", str(e))
