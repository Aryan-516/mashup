from flask import Flask, render_template, request
import os
import yt_dlp
from pydub import AudioSegment
import zipfile
import smtplib
from email.message import EmailMessage

app = Flask(__name__)

# ----------------------------
# CONFIGURE YOUR EMAIL HERE
# ----------------------------
SENDER_EMAIL = "vansgarg55@gmail.com"
APP_PASSWORD = "yqjnzlgyrnacpbnr"


# ----------------------------
# Download Videos
# ----------------------------
def get_music(artist, num):
    os.makedirs("temp_audio", exist_ok=True)

    search_query = f"ytsearch{num}:{artist} music"

    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': 'temp_audio/%(title)s.%(ext)s',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
        }],
        'quiet': True
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([search_query])


# ----------------------------
# Cut Audio
# ----------------------------
def extract_segments(duration):
    trimmed_files = []

    for file in os.listdir("temp_audio"):
        if file.endswith(".mp3"):
            path = os.path.join("temp_audio", file)
            audio = AudioSegment.from_mp3(path)

            trimmed = audio[:duration * 1000]

            new_path = os.path.join("temp_audio", "segment_" + file)
            trimmed.export(new_path, format="mp3")

            trimmed_files.append(new_path)

    return trimmed_files


# ----------------------------
# Merge
# ----------------------------
def create_mashup(files):
    os.makedirs("mashups", exist_ok=True)

    combined = AudioSegment.empty()

    for file in files:
        audio = AudioSegment.from_mp3(file)
        combined += audio

    final_path = os.path.join("mashups", "mashup.mp3")
    combined.export(final_path, format="mp3")

    return final_path


# ----------------------------
# Zip File
# ----------------------------
def compress_result(filepath):
    os.makedirs("archives", exist_ok=True)

    zip_path = "archives/mashup.zip"

    with zipfile.ZipFile(zip_path, 'w') as zipf:
        zipf.write(filepath, arcname="mashup.mp3")

    return zip_path


# ----------------------------
# Send Email
# ----------------------------
def email_result(receiver_email, attachment_path):

    msg = EmailMessage()
    msg['Subject'] = "Your Custom Mashup"
    msg['From'] = SENDER_EMAIL
    msg['To'] = receiver_email
    msg.set_content("Here's your personalized music mashup. Have fun listening!")

    with open(attachment_path, 'rb') as f:
        file_data = f.read()

    msg.add_attachment(file_data,
                       maintype='application',
                       subtype='zip',
                       filename="custom_mashup.zip")

    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
        smtp.login(SENDER_EMAIL, APP_PASSWORD)
        smtp.send_message(msg)


# ----------------------------
# ROUTE
# ----------------------------
@app.route("/", methods=["GET", "POST"])
def home():
    message = ""

    if request.method == "POST":
        artist = request.form["singer"]
        num = int(request.form["num"])
        duration = int(request.form["duration"])
        email = request.form["email"]

        if num <= 10:
            message = "Number of videos must be greater than 10"
            return render_template("index.html", message=message)

        if duration <= 20:
            message = "Duration must be greater than 20 seconds"
            return render_template("index.html", message=message)

        try:
            get_music(artist, num)
            files = extract_segments(duration)
            final_file = create_mashup(files)
            zip_path = compress_result(final_file)

            email_result(email, zip_path)

            message = "Mashup created and emailed successfully!"

        except Exception as e:
            message = f"Error: {str(e)}"

    return render_template("index.html", message=message)


if __name__ == "__main__":
    app.run(debug=True)
