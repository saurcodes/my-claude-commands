# YouTube Ringtone Converter

A web application that converts YouTube videos to 30-second MP3 ringtones with built-in compliance checking.

## Features

- ✅ YouTube URL validation
- ⚖️ Compliance checking for copyrighted content
- 🎵 Automatic conversion to 30-second ringtone format
- 📱 Optimized MP3 output (128kbps, 44.1kHz)
- 🖥️ Clean, responsive web interface
- 🛡️ Built-in safety measures

## Compliance Features

- Blocks content with copyrighted keywords
- Limits video duration (max 10 minutes)
- YouTube domain validation
- Warning system for potentially protected content

## Prerequisites

Before running this application, you need:

1. **Node.js** (v14 or higher)
2. **FFmpeg** installed on your system
3. **yt-dlp** installed on your system

### Installing FFmpeg

**macOS (using Homebrew):**
```bash
brew install ffmpeg
```

**Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install ffmpeg
```

**Windows:**
Download from https://ffmpeg.org/download.html

### Installing yt-dlp

**macOS (using Homebrew):**
```bash
brew install yt-dlp
```

**Ubuntu/Debian:**
```bash
sudo apt install yt-dlp
```

**Windows:**
```bash
pip install yt-dlp
```

## Installation

1. Clone or download this project
2. Install dependencies:
   ```bash
   npm install
   ```

## Usage

1. Start the server:
   ```bash
   npm start
   ```

   For development with auto-reload:
   ```bash
   npm run dev
   ```

2. Open your browser and go to `http://localhost:3000`

3. Enter a YouTube URL and click "Check Compliance"

4. If the video passes compliance checks, click "Convert to Ringtone"

5. Download your 30-second MP3 ringtone

## API Endpoints

- `POST /api/validate-url` - Validate YouTube URL and check compliance
- `POST /api/convert` - Convert YouTube video to ringtone
- `GET /download/:filename` - Download converted ringtone

## Legal Notice

⚠️ **Important**: This tool is for educational and personal use only. Please ensure you have the right to download and convert the content you're accessing. Respect copyright laws and YouTube's Terms of Service.

## Compliance Guidelines

- Only convert videos you have permission to use
- Avoid copyrighted music from major labels
- Use for personal purposes only
- Respect content creators' rights

## Troubleshooting

**"FFmpeg not found" error:**
- Make sure FFmpeg is installed and available in your PATH

**"yt-dlp not found" error:**
- Make sure yt-dlp is installed and available in your PATH

**Conversion fails:**
- Check if the video is available and not restricted
- Ensure the video is not too long (max 10 minutes)
- Try a different video

## Contributing

Feel free to contribute by:
- Reporting bugs
- Suggesting features
- Submitting pull requests

## License

MIT License - see LICENSE file for details