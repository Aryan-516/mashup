# 🎵 Song Mashup Generator

This project is a simple web-based Song Mashup Generator built using Python and Flask.

## 📌 What This Project Does

- Takes artist name as input
- Downloads multiple songs from YouTube
- Cuts the first few seconds from each song
- Merges all clips into a single mashup
- Creates a ZIP file
- Sends the mashup to the user's email

There are two parts in this repository:

## 🖥 Program 1 (CLI Version)

A command line tool where the user runs:

python <rollnumber>.py "Artist Name" <Number of Videos> <Duration> <Output File>

Example:
python 102303137.py "Yo Yo Honey Singh" 20 30 final.mp3

This will:
- Download 20 songs
- Cut first 30 seconds from each
- Merge them into final.mp3

---

## 🌐 Program 2 (Web Version)

A Flask web application where the user:

1. Enters artist name
2. Enters number of videos
3. Enters duration
4. Provides email address

The system:
- Generates mashup
- Creates ZIP file
- Sends it to the given email

---

## 🛠 Technologies Used

- Python 3.10
- Flask
- yt-dlp
- pydub
- ffmpeg
- smtplib (for email)

---



