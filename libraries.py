import os
import requests
from urllib.parse import urlparse

def download_image_from_url():
    """
    Prompts the user for a URL, downloads the image, and saves it
    to a 'Fetched_Images' directory.
    """
    # 1. Prompt the user for the URL
    image_url = input("https://images.unsplash.com/photo-1758072328635-586f3c121af2?q=80&w=1470&auto=format&fit=crop&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D").strip()
    
    # Check if the URL is empty
    if not image_url:
        print("URL cannot be empty. Please try again.")
        return

    # 2. Create the directory
    save_directory = "Fetched_Images"
    try:
        os.makedirs(save_directory, exist_ok=True)
        print(f"Directory '{save_directory}' created or already exists.")
    except OSError as e:
        print(f"Error creating directory: {e}")
        return

    # 3. Download the image
    try:
        print(f"Downloading image from {image_url}...")
        response = requests.get(image_url, stream=True, timeout=10)
        
        # Raise an exception for bad HTTP status codes (4xx or 5xx)
        response.raise_for_status()

        # 4. Extract or generate a filename
        # This gets the path part of the URL (e.g., /path/to/image.jpg)
        parsed_url = urlparse(image_url)
        # os.path.basename gets the filename from the path
        filename = os.path.basename(parsed_url.path)
        
        # If no filename is found, create a generic one
        if not filename:
            filename = "downloaded_image.jpg"
        
        file_path = os.path.join(save_directory, filename)

        # 5. Save the image in binary mode
        with open(file_path, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
        
        print(f"Image successfully downloaded and saved to '{file_path}'")

    except requests.exceptions.HTTPError as e:
        print(f"HTTP Error: {e}. The URL might be incorrect or the image is not available.")
    except requests.exceptions.ConnectionError as e:
        print(f"Connection Error: {e}. Please check your internet connection or the URL.")
    except requests.exceptions.Timeout as e:
        print(f"Timeout Error: {e}. The request took too long to complete.")
    except requests.exceptions.RequestException as e:
        print(f"An unexpected error occurred: {e}")

# Run the function
if __name__ == "__main__":
    download_image_from_url()