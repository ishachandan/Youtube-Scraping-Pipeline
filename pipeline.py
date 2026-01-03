import os
import pandas as pd
import yt_dlp
from youtube_transcript_api import YouTubeTranscriptApi
from faster_whisper import WhisperModel
from datetime import datetime

OUTPUT_DIR = "audio"
os.makedirs(OUTPUT_DIR, exist_ok=True)

MODEL = WhisperModel("small")



# LOGGING FUNCTION
def log(level, message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{timestamp}] [{level}] {message}")


# Extract Video ID
def extract_video_id(link):
    if "v=" in link:
        return link.split("v=")[1].split("&")[0]
    elif "youtu.be/" in link:
        return link.split("youtu.be/")[1].split("?")[0]
    else:
        return None



# Step 1 : yt-dlp Audio Download
def download_audio(link):
    video_id = extract_video_id(link)
    outpath = os.path.join(OUTPUT_DIR, f"{video_id}.mp3")

    if os.path.exists(outpath):
        log("INFO", f"Audio already downloaded for {link}")
        return outpath

    log("INFO", f"Attempting yt-dlp download for: {link}")

    ydl_opts = {
        "format": "bestaudio/best",
        "outtmpl": outpath,
        "quiet": True,
        "no_warnings": True
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([link])
        log("INFO", f"Downloaded audio -> {outpath}")
        return outpath
    except Exception as e:
        log("ERROR", f"yt-dlp failed for {link}: {e}")
        return None


# Step 2 : Try YouTube Captions
def get_captions(video_id):
    log("INFO", f"Trying YouTubeTranscriptAPI for video: {video_id}")

    try:
        transcript = YouTubeTranscriptApi.get_transcript(video_id)
        text = " ".join([t["text"] for t in transcript])
        log("INFO", f"Transcript obtained from captions for {video_id}")
        return text
    except Exception:
        log("WARNING", f"No captions available for {video_id}")
        return None



# Step 3 : Whisper Fallback
def transcribe_audio(filepath):
    log("INFO", f"Running Whisper transcription for: {filepath}")

    try:
        segments, _ = MODEL.transcribe(filepath)
        text = " ".join([seg.text for seg in segments])
        log("INFO", "Whisper transcription successful")
        return text
    except Exception as e:
        log("ERROR", f"Whisper failed: {e}")
        return None



# PROCESS EACH LINK
def process_link(link):
    log("INFO", f"==============================")
    log("INFO", f"Processing: {link}")

    video_id = extract_video_id(link)
    if not video_id:
        log("ERROR", f"Invalid YouTube link: {link}")
        return ""

    # Fallback 1: Captions
    captions = get_captions(video_id)
    if captions:
        return captions

    # Step 1: yt-dlp download
    filepath = download_audio(link)

    # Fallback 2: Whisper
    if filepath:
        transcript = transcribe_audio(filepath)
        if transcript:
            return transcript

    log("ERROR", f"All fallback methods failed for: {link}")
    return ""



# MAIN PIPELINE
if __name__ == "__main__":
    df = pd.read_csv("links.csv")

    
    if "transcript" not in df.columns:
        df["transcript"] = ""

    for idx, row in df.iterrows():
        link = row["link"]

        log("INFO", f"Starting pipeline for row {idx}")

        output = process_link(link)

      
        df.at[idx, "transcript"] = output

       
        df.to_csv("links.csv", index=False)

        log("INFO", f"Transcript saved for link {idx}")

    log("INFO", "All links processed successfully!")
