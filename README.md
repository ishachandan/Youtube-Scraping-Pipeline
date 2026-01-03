# YouTube Transcript Extractor

A Python pipeline that extracts transcripts from YouTube videos using multiple fallback methods to ensure maximum success rate.

## Features

- **Multi-method transcript extraction**:
  1. YouTube captions (fastest, if available)
  2. Audio download via yt-dlp
  3. Whisper AI transcription (fallback for videos without captions)
- **Batch processing** from CSV file
- **Progress tracking** with detailed logging
- **Resume capability** - skips already downloaded audio files

## Requirements

- Python 3.8+
- FFmpeg (required for audio processing)

## Installation

1. Clone this repository:
```bash
git clone <repository-url>
cd <repository-name>
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Install FFmpeg:
   - **Windows**: Download from [ffmpeg.org](https://ffmpeg.org/download.html)
   - **macOS**: `brew install ffmpeg`
   - **Linux**: `sudo apt install ffmpeg`

## Usage

1. Create a `links.csv` file with YouTube links:
```csv
link,transcript
https://www.youtube.com/watch?v=VIDEO_ID1,
https://www.youtube.com/watch?v=VIDEO_ID2,
```

2. Run the pipeline:
```bash
python pipeline.py
```

3. The script will:
   - Process each video link
   - Extract transcripts using the best available method
   - Save results back to `links.csv`
   - Download audio files to the `audio/` directory (if needed)

## How It Works

1. **Caption Extraction**: First attempts to fetch official YouTube captions
2. **Audio Download**: If captions unavailable, downloads audio using yt-dlp
3. **Whisper Transcription**: Uses Faster-Whisper AI model to transcribe downloaded audio
4. **CSV Update**: Saves transcript to the CSV file after each successful extraction

## Output

- Transcripts are saved in the `transcript` column of `links.csv`
- Audio files are stored in the `audio/` directory (can be deleted after processing)
- Detailed logs show progress and any errors

## Project Structure

```
.
├── pipeline.py          # Main script
├── requirements.txt     # Python dependencies
├── links.csv           # Input/output CSV file
├── audio/              # Downloaded audio files (generated)
└── README.md           # This file
```

## Notes

- The Whisper model downloads automatically on first run (~500MB for "small" model)
- Audio files are kept to avoid re-downloading if the script is run again
- Processing time varies based on video length and method used

## License

MIT License
