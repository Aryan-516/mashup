import sys
import os
from pydub import AudioSegment
import yt_dlp


# Validate command line arguments
def check_arguments():
    if len(sys.argv) != 5:
        print("Usage: python <script>.py <ArtistName> <VideoCount> <ClipLength> <ResultFile>")
        sys.exit(1)

    artist = sys.argv[1]
    video_count = int(sys.argv[2])
    clip_length = int(sys.argv[3])
    result_file = sys.argv[4]

    if video_count <= 10:
        print("Video count must exceed 10")
        sys.exit(1)

    if clip_length <= 20:
        print("Clip length must be more than 20 seconds")
        sys.exit(1)

    return artist, video_count, clip_length, result_file


# Fetch songs from YouTube
def fetch_songs(artist, count):
    os.makedirs("temp_downloads", exist_ok=True)

    search_term = f"ytsearch{count}:{artist} music"

    download_settings = {
        'format': 'bestaudio/best',
        'outtmpl': 'temp_downloads/%(title)s.%(ext)s',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
        }],
        'quiet': True
    }

    with yt_dlp.YoutubeDL(download_settings) as downloader:
        downloader.download([search_term])


# Trim initial segments
def trim_clips(length):
    processed_clips = []

    for filename in os.listdir("temp_downloads"):
        if filename.endswith(".mp3"):
            full_path = os.path.join("temp_downloads", filename)
            track = AudioSegment.from_mp3(full_path)

            segment = track[:length * 1000]

            trimmed_path = os.path.join("temp_downloads", "trimmed_" + filename)
            segment.export(trimmed_path, format="mp3")

            processed_clips.append(trimmed_path)

    return processed_clips


# Combine all trimmed tracks
def combine_tracks(clip_list, output_name):
    os.makedirs("results", exist_ok=True)

    merged = AudioSegment.empty()

    for clip in clip_list:
        track = AudioSegment.from_mp3(clip)
        merged += track

    output_path = os.path.join("results", output_name)
    merged.export(output_path, format="mp3")

    print("Mashup generated successfully at:", output_path)


# Main program flow
if __name__ == "__main__":
    try:
        artist, video_count, clip_length, result_file = check_arguments()
        fetch_songs(artist, video_count)
        clips = trim_clips(clip_length)
        combine_tracks(clips, result_file)

    except Exception as error:
        print("An error occurred:", str(error))
