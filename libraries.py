import requests
import os
from urllib.parse import urlparse
import uuid

def sanitize_filename(filename):
    # Remove invalid characters for Windows filenames
    return "".join(c for c in filename if c.isalnum() or c in (' ', '.', '_', '-')).rstrip()

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    urls = input("Please enter image URLs (comma-separated): ").split(",")

    os.makedirs("Fetched_Images", exist_ok=True)

    for url in urls:
        url = url.strip()
        if not url:
            print("✗ Skipped: Empty URL.")
            continue
        print(f"Debug: Processing URL: {url}")

        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()

            content_type = response.headers.get("Content-Type", "")
            if not content_type.startswith("image/"):
                print(f"✗ Skipped: {url} is not an image.")
                continue

            parsed_url = urlparse(url)
            filename = os.path.basename(parsed_url.path)
            if not filename or '.' not in filename:
                ext = content_type.split('/')[-1] or 'jpg'
                filename = f"downloaded_image_{uuid.uuid4().hex[:8]}.{ext}"
            filename = sanitize_filename(filename)

            filepath = os.path.join("Fetched_Images", filename)
            if os.path.exists(filepath):
                print(f"✗ Skipped: {filename} already exists.")
                continue

            with open(filepath, 'wb') as f:
                f.write(response.content)

            print(f"✓ Successfully fetched: {filename}")
            print(f"✓ Image saved to {filepath}")

        except requests.exceptions.RequestException as e:
            print(f"✗ Connection error for {url}: {e}")
        except Exception as e:
            print(f"✗ An error occurred for {url}: {e}")

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()