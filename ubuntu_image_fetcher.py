import requests
import os
from urllib.parse import urlparse

def main():
    # Display welcome message with Ubuntu philosophy
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")
    
    # Get URL from user input
    url = input("Please enter the image URL: ")
    
    try:
        # Create directory if it doesn't exist
        # exist_ok=True means it won't error if directory already exists
        os.makedirs("Fetched_Images", exist_ok=True)
        
        # Fetch the image from the web
        # timeout=10 means we'll wait max 10 seconds for response
        response = requests.get(url, timeout=10)
        
        # Check if the request was successful (status code 200-299)
        # This will raise an exception for 4xx and 5xx status codes
        response.raise_for_status()
        
        # Extract filename from URL or generate one if not available
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        
        # If no filename found in URL, use a default name
        if not filename or '.' not in filename:
            filename = "downloaded_image.jpg"
            
        # Create full filepath by joining directory and filename
        filepath = os.path.join("Fetched_Images", filename)
        
        # Save the image in binary mode ('wb' = write binary)
        with open(filepath, 'wb') as f:
            f.write(response.content)
            
        # Display success messages
        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")
        print("\nConnection strengthened. Community enriched.")
        
    except requests.exceptions.RequestException as e:
        # Handle network-related errors (timeout, connection error, etc.)
        print(f"✗ Connection error: {e}")
    except Exception as e:
        # Handle any other unexpected errors
        print(f"✗ An error occurred: {e}")

# This ensures main() only runs when script is executed directly
if __name__ == "__main__":
    main()