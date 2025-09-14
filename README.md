# 🎙️ Podcast Audio to Video Converter

A simple GUI application that converts audio files (podcasts) into video files suitable for uploading to video platforms like YouTube, Instagram, TikTok, etc.

## Features

- **Easy-to-use GUI**: Simple drag-and-drop interface
- **Multiple audio formats**: Supports MP3, WAV, M4A, AAC, FLAC, OGG
- **Custom backgrounds**: Use your own image or create a default podcast background
- **Batch conversion**: Convert multiple files at once
- **Progress tracking**: Real-time conversion progress
- **High-quality output**: 1920x1080 MP4 videos with AAC audio

## Quick Start

### Option 1: Use the Executable (Recommended)
1. Download `PodcastConverter.exe` 
2. Double-click to run - no installation required!
3. Select your audio files
4. Choose output folder
5. Click "Convert to Video"

### Option 2: Run from Source
1. Install Python 3.7+
2. Install requirements:
   ```
   pip install -r requirements.txt
   ```
3. Run the application:
   ```
   python podcast_converter.py
   ```

## How to Use

1. **Select Audio Files**: Click "Choose Audio Files" and select your podcast audio files
2. **Background Image** (Optional): 
   - Click "Choose Background Image" to use your own image, OR
   - Click "Create Default Background" to generate a podcast-themed background
3. **Output Directory**: Choose where to save the converted videos (defaults to Desktop/Converted_Videos)
4. **Convert**: Click "🎬 Convert to Video" and wait for completion

## Building the Executable

To build your own executable:

```bash
# Install dependencies
pip install -r requirements.txt

# Build executable
pyinstaller -F --windowed --name="PodcastConverter" podcast_converter.py
```

Or run the provided batch file:
```
build_executable.bat
```

## Output

- **Format**: MP4 video files
- **Resolution**: 1920x1080 (Full HD)
- **Frame Rate**: 24 FPS
- **Audio**: AAC codec, same quality as input
- **Naming**: Original filename + "_video.mp4"

## System Requirements

- Windows 10/11
- ~100MB free disk space for executable
- Additional space for video output files

## Tips

- For best results, use audio files with good quality (192 kbps or higher)
- Background images should ideally be 1920x1080 for perfect fit
- Conversion time depends on audio length and your computer's performance
- The default background works great if you don't have a custom image

## Troubleshooting

**"Missing Dependencies" error**: Make sure all packages are installed correctly
**Long conversion times**: This is normal for longer audio files
**Audio sync issues**: Try using different audio formats (MP3 usually works best)

---

Perfect for podcasters, content creators, and anyone who wants to turn audio into video content for social media platforms!
