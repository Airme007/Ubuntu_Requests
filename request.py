import requests
import os
import hashlib
from urllib.parse import urlparse

def fetch_image(url):
    try:
        # Create directory if it doesn't exist
        os.makedirs("Fetched_Images", exist_ok=True)
        
        # Fetch the image
        headers = {"User-Agent": "UbuntuImageFetcher/1.0"}
        response = request.get(url, headers=headers,  timeout=10, stream=True)
        response.raise_for_status()  # Raise exception for bad status codes
        
        # Check Content-Type
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f" Skipping: {url} is not an image (Content-Type: {content_type})")
            return

        # Limit file size (e.g., max 5MB)
        content_length = response.headers.get("Content-Length")
        if content_length and int(content_length) > 5 * 1024 * 1024:
            print(f" Skipping: {url} is too large (>5MB)")
            return
        
        # Extract filename from URL or generate one
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        if not filename:
            filename = "downloaded_image.jpg"
        
        # Generate file hash to check for duplicates
        file_content = response.content
        file_hash = hashlib.md5(file_content).hexdigest()

        for existing_file in os.listdir("Fetched_Images"):
            existing_path = os.path.join("Fetched_Images", existing_file)
            with open(existing_path, "rb") as f:
                if hashlib.md5(f.read()).hexdigest() == file_hash:
                    print(f"Duplicate found: {filename} already exists as {existing_file}")
                    return
            
        # Save the image
        filepath = os.path.join("Fetched_Images", filename)
        
        with open(filepath, 'wb') as f:
            f.write(response.content)
            
        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An unexpected error occurred: {e}")

def main():
    print(" Welcome to the Ubuntu Image Fetcher ")
    print("A tool for mindfully collecting images from the web\n")

    # Get multiple URLs
    urls = input("Please enter one or more image URLs (comma-separated): ").split(",")

    for url in urls:
        url = url.strip()
        if url:
            fetch_image(url)

    print("\n Connection strengthened. Community enriched.")

if __name__ == "__main__":
    main()