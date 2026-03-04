import os
import re
import subprocess
import sys

from tqdm import tqdm


def parse_links(filepath):
    links = []
    with open(filepath) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            md_match = re.search(r"\[.*?\]\((.*?)\)", line)
            if md_match:
                links.append(md_match.group(1))
            else:
                links.append(line)
    return links


def main():
    links = parse_links("links.txt")

    video_links = []
    non_video_links = []
    for url in links:
        if "reddit.com" in url:
            non_video_links.append(url)
        else:
            video_links.append(url)

    if non_video_links:
        with open("non_video.txt", "w") as f:
            for url in non_video_links:
                f.write(url + "\n")
        print(f"Wrote {len(non_video_links)} Reddit link(s) to non_video.txt")

    print(f"Found {len(video_links)} videos to download")

    os.makedirs("downloads", exist_ok=True)

    failed = []
    for url in tqdm(video_links, desc="Downloading"):
        result = subprocess.run(
            ["yt-dlp", "-o", "downloads/%(title)s.%(ext)s", url],
            capture_output=True,
        )
        if result.returncode != 0:
            failed.append(url)

    successful = len(video_links) - len(failed)
    print(f"\nDownloaded {successful}/{len(video_links)} videos")

    if failed:
        print("\nFailed URLs:")
        for url in failed:
            print(f"  {url}")
        sys.exit(1)


if __name__ == "__main__":
    main()
