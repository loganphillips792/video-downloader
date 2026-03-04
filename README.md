# video-downloader

Batch-download videos from a list of URLs using `yt-dlp`.

## Setup

1. Install [yt-dlp](https://github.com/yt-dlp/yt-dlp)
2. Install Python dependencies:
   ```
   pip install tqdm
   ```

## Usage

1. Add video URLs to `links.txt` (one per line). Markdown-formatted links like `[title](url)` are also supported.
2. Run the script:
   ```
   python download.py
   ```

Videos will be saved to the `downloads/` folder.
