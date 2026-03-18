#!/bin/bash

echo "🎵 YouTube Ringtone Converter - Dependency Installation"
echo "======================================================"

# Check if running on macOS
if [[ "$OSTYPE" == "darwin"* ]]; then
    echo "Detected macOS - using Homebrew"

    # Check if brew is installed
    if ! command -v brew &> /dev/null; then
        echo "❌ Homebrew not found. Please install Homebrew first:"
        echo "   /bin/bash -c \"\$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)\""
        exit 1
    fi

    echo "📦 Installing FFmpeg..."
    brew install ffmpeg

    echo "📦 Installing yt-dlp..."
    brew install yt-dlp

elif [[ "$OSTYPE" == "linux-gnu"* ]]; then
    echo "Detected Linux"

    # Check if apt is available (Ubuntu/Debian)
    if command -v apt &> /dev/null; then
        echo "📦 Installing FFmpeg and yt-dlp..."
        sudo apt update
        sudo apt install -y ffmpeg yt-dlp
    # Check if yum is available (CentOS/RHEL)
    elif command -v yum &> /dev/null; then
        echo "📦 Installing FFmpeg..."
        sudo yum install -y epel-release
        sudo yum install -y ffmpeg
        echo "📦 Installing yt-dlp..."
        pip3 install yt-dlp
    else
        echo "❌ Unsupported Linux distribution. Please install ffmpeg and yt-dlp manually."
        exit 1
    fi

else
    echo "❌ Unsupported operating system: $OSTYPE"
    echo "Please install FFmpeg and yt-dlp manually:"
    echo "- FFmpeg: https://ffmpeg.org/download.html"
    echo "- yt-dlp: pip install yt-dlp"
    exit 1
fi

echo ""
echo "✅ Dependencies installed successfully!"
echo ""
echo "🔍 Verifying installations..."

# Check FFmpeg
if command -v ffmpeg &> /dev/null; then
    echo "✅ FFmpeg: $(ffmpeg -version 2>&1 | head -1)"
else
    echo "❌ FFmpeg not found in PATH"
fi

# Check yt-dlp
if command -v yt-dlp &> /dev/null; then
    echo "✅ yt-dlp: $(yt-dlp --version)"
else
    echo "❌ yt-dlp not found in PATH"
fi

echo ""
echo "🚀 Ready to run the YouTube Ringtone Converter!"
echo "   Run: npm start"