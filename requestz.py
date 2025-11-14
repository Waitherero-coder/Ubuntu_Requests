import requests
import os
from urllib.parse import urlparse
import hashlib

def is_image_response(response):
    """Check that the URL actually returned an image."""
    content_type = response.headers.get("Content-Type", "").lower()
    return content_type.startswith("image/")

def generate_hash(content):
    """Generate a hash of the image content to detect duplicates."""
    return hashlib.md5(content).hexdigest()

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Community: Accept multiple URLs separated by spaces
    urls = input("Enter one or more image URLs (separate with spaces): ").split()

    # Practicality + Sharing: Create directory if needed
    os.makedirs("Fetched_Images", exist_ok=True)

    # Track downloaded image hashes for duplicate detection
    downloaded_hashes = set()

    for url in urls:
        print(f"\nFetching: {url}")

        # Warn about untrusted sites
        if not (url.startswith("http://") or url.startswith("https://")):
            print("Invalid or unsafe URL. Skipping.")
            continue

        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()  # error for bad codes

            # Check if content is an image
            if not is_image_response(response):
                print("The URL did not return an image. Skipping.")
                continue

            # Prevent duplicates using hash of file data
            img_hash = generate_hash(response.content)
            if img_hash in downloaded_hashes:
                print("Duplicate image detected. Skipping download.")
                continue
            downloaded_hashes.add(img_hash)

            # Extract filename or generate default
            parsed_url = urlparse(url)
            filename = os.path.basename(parsed_url.path)

            if not filename:
                filename = "image_" + img_hash[:8] + ".jpg"  # unique fallback

            # Save file path
            filepath = os.path.join("Fetched_Images", filename)

            # Save the image in binary mode
            with open(filepath, "wb") as file:
                file.write(response.content)

            print(f"Successfully fetched!!: {filename}")
            print(f"Image saved at {filepath}")

        except requests.exceptions.RequestException as e:
            # Respect: graceful network error handling
            print(f"Network error: {e}")
        except Exception as e:
            print(f"Unexpected error: {e}")

    print("\nConnection strengthened. Community enriched.")
    print("Sharing preserved. Safety respected.")

if __name__ == "__main__":
    main()
