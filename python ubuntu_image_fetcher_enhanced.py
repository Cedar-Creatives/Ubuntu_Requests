import requests
import os
import hashlib
import mimetypes
from urllib.parse import urlparse, urlunparse
from pathlib import Path
import json
import time
from typing import List, Dict, Tuple, Optional

class UbuntuImageFetcher:
    """
    Enhanced Ubuntu Image Fetcher with security features and duplicate prevention.
    Embodies Ubuntu principles: Community, Respect, Sharing, and Practicality.
    """
    
    def __init__(self, base_dir: str = "Fetched_Images"):
        self.base_dir = Path(base_dir)
        self.metadata_file = self.base_dir / "download_metadata.json"
        self.downloaded_hashes = self.load_metadata()
        
        # Security configurations
        self.max_file_size = 50 * 1024 * 1024  # 50MB limit
        self.allowed_mime_types = {
            'image/jpeg', 'image/jpg', 'image/png', 'image/gif', 
            'image/webp', 'image/bmp', 'image/tiff'
        }
        self.safe_extensions = {'.jpg', '.jpeg', '.png', '.gif', '.webp', '.bmp', '.tiff'}
        self.timeout = 30
        
        # Create directory structure
        self.base_dir.mkdir(exist_ok=True)
    
    def load_metadata(self) -> Dict[str, Dict]:
        """Load metadata about previously downloaded images."""
        try:
            if self.metadata_file.exists():
                with open(self.metadata_file, 'r') as f:
                    return json.load(f)
        except Exception as e:
            print(f"⚠️  Warning: Could not load metadata: {e}")
        return {}
    
    def save_metadata(self):
        """Save metadata about downloaded images."""
        try:
            with open(self.metadata_file, 'w') as f:
                json.dump(self.downloaded_hashes, f, indent=2)
        except Exception as e:
            print(f"⚠️  Warning: Could not save metadata: {e}")
    
    def calculate_file_hash(self, content: bytes) -> str:
        """Calculate SHA-256 hash of file content for duplicate detection."""
        return hashlib.sha256(content).hexdigest()
    
    def is_safe_url(self, url: str) -> Tuple[bool, str]:
        """
        Validate URL for security concerns.
        Returns (is_safe, reason_if_not_safe)
        """
        try:
            parsed = urlparse(url)
            
            # Check for valid scheme
            if parsed.scheme not in ['http', 'https']:
                return False, f"Unsafe scheme: {parsed.scheme}. Only HTTP/HTTPS allowed."
            
            # Check for suspicious patterns
            suspicious_patterns = ['localhost', '127.0.0.1', '0.0.0.0', '10.', '192.168.', '172.']
            if any(pattern in parsed.netloc.lower() for pattern in suspicious_patterns):
                return False, f"Potentially unsafe internal/local address: {parsed.netloc}"
            
            # Check for extremely long URLs (potential attack vector)
            if len(url) > 2048:
                return False, "URL too long (potential security risk)"
                
            return True, ""
            
        except Exception as e:
            return False, f"Invalid URL format: {e}"
    
    def validate_response_headers(self, response: requests.Response, url: str) -> Tuple[bool, str, str]:
        """
        Validate HTTP response headers for security and content type.
        Returns (is_valid, error_message, suggested_filename)
        """
        headers = response.headers
        
        # Check Content-Type header
        content_type = headers.get('content-type', '').lower().split(';')[0]
        if content_type not in self.allowed_mime_types:
            return False, f"Unsupported content type: {content_type}. Expected image type.", ""
        
        # Check Content-Length if present
        content_length = headers.get('content-length')
        if content_length:
            try:
                size = int(content_length)
                if size > self.max_file_size:
                    return False, f"File too large: {size} bytes (max: {self.max_file_size})", ""
            except ValueError:
                pass  # Invalid content-length header, we'll check actual size later
        
        # Extract filename from Content-Disposition header if available
        content_disposition = headers.get('content-disposition', '')
        suggested_filename = ""
        if 'filename=' in content_disposition:
            try:
                # Parse filename from Content-Disposition header
                filename_part = content_disposition.split('filename=')[1]
                suggested_filename = filename_part.strip('"\'')
                # Security: sanitize the filename
                suggested_filename = self.sanitize_filename(suggested_filename)
            except:
                pass
        
        # If no filename from header, extract from URL
        if not suggested_filename:
            parsed_url = urlparse(url)
            suggested_filename = os.path.basename(parsed_url.path)
            suggested_filename = self.sanitize_filename(suggested_filename)
        
        # If still no filename, generate one based on content type
        if not suggested_filename or '.' not in suggested_filename:
            extension = mimetypes.guess_extension(content_type) or '.jpg'
            suggested_filename = f"image_{int(time.time())}{extension}"
        
        return True, "", suggested_filename
    
    def sanitize_filename(self, filename: str) -> str:
        """Sanitize filename to prevent directory traversal and other attacks."""
        if not filename:
            return ""
        
        # Remove directory traversal attempts
        filename = os.path.basename(filename)
        
        # Remove or replace dangerous characters
        dangerous_chars = '<>:"/\\|?*'
        for char in dangerous_chars:
            filename = filename.replace(char, '_')
        
        # Ensure safe extension
        name, ext = os.path.splitext(filename)
        if ext.lower() not in self.safe_extensions:
            ext = '.jpg'  # Default to safe extension
        
        # Limit filename length
        if len(name) > 100:
            name = name[:100]
        
        return f"{name}{ext}"
    
    def download_single_image(self, url: str) -> Tuple[bool, str]:
        """
        Download a single image with all security checks and duplicate prevention.
        Returns (success, message)
        """
        print(f"\n🔄 Processing: {url}")
        
        # Step 1: URL Safety Check
        is_safe, safety_reason = self.is_safe_url(url)
        if not is_safe:
            return False, f"❌ URL Safety Check Failed: {safety_reason}"
        
        try:
            # Step 2: Make HEAD request first to check headers without downloading content
            print("🔍 Checking resource headers...")
            head_response = requests.head(url, timeout=self.timeout, allow_redirects=True)
            head_response.raise_for_status()
            
            # Step 3: Validate response headers
            is_valid, validation_error, suggested_filename = self.validate_response_headers(head_response, url)
            if not is_valid:
                return False, f"❌ Header Validation Failed: {validation_error}"
            
            # Step 4: Download the actual content
            print("⬇️  Downloading image content...")
            response = requests.get(url, timeout=self.timeout, stream=True)
            response.raise_for_status()
            
            # Step 5: Check actual content size while downloading
            content = b''
            downloaded_size = 0
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    downloaded_size += len(chunk)
                    if downloaded_size > self.max_file_size:
                        return False, f"❌ File too large: {downloaded_size} bytes (max: {self.max_file_size})"
                    content += chunk
            
            # Step 6: Check for duplicates using content hash
            file_hash = self.calculate_file_hash(content)
            if file_hash in self.downloaded_hashes:
                existing_info = self.downloaded_hashes[file_hash]
                return False, f"🔄 Duplicate detected: Already saved as {existing_info['filename']} on {existing_info['date']}"
            
            # Step 7: Final filename preparation
            final_filename = suggested_filename
            filepath = self.base_dir / final_filename
            
            # Handle filename conflicts
            counter = 1
            while filepath.exists():
                name, ext = os.path.splitext(suggested_filename)
                final_filename = f"{name}_{counter}{ext}"
                filepath = self.base_dir / final_filename
                counter += 1
            
            # Step 8: Save the file
            with open(filepath, 'wb') as f:
                f.write(content)
            
            # Step 9: Update metadata
            self.downloaded_hashes[file_hash] = {
                'filename': final_filename,
                'url': url,
                'date': time.strftime('%Y-%m-%d %H:%M:%S'),
                'size': len(content),
                'content_type': response.headers.get('content-type', 'unknown')
            }
            self.save_metadata()
            
            return True, f"✅ Successfully saved: {final_filename} ({len(content)} bytes)"
            
        except requests.exceptions.Timeout:
            return False, f"❌ Timeout: Server took longer than {self.timeout} seconds to respond"
        except requests.exceptions.ConnectionError:
            return False, "❌ Connection Error: Could not connect to server"
        except requests.exceptions.HTTPError as e:
            return False, f"❌ HTTP Error: {e}"
        except requests.exceptions.RequestException as e:
            return False, f"❌ Request Error: {e}"
        except Exception as e:
            return False, f"❌ Unexpected Error: {e}"
    
    def download_multiple_images(self, urls: List[str]):
        """Download multiple images with progress reporting."""
        print(f"\n🚀 Starting download of {len(urls)} images...")
        print("=" * 60)
        
        results = {'success': 0, 'failed': 0, 'duplicates': 0}
        
        for i, url in enumerate(urls, 1):
            print(f"\n📸 Image {i}/{len(urls)}")
            success, message = self.download_single_image(url.strip())
            
            if success:
                results['success'] += 1
                print(f"   {message}")
            else:
                if "Duplicate detected" in message:
                    results['duplicates'] += 1
                else:
                    results['failed'] += 1
                print(f"   {message}")
        
        # Final summary
        print("\n" + "=" * 60)
        print("📊 DOWNLOAD SUMMARY")
        print(f"✅ Successful downloads: {results['success']}")
        print(f"🔄 Duplicates skipped: {results['duplicates']}")
        print(f"❌ Failed downloads: {results['failed']}")
        print(f"📁 Images saved to: {self.base_dir.absolute()}")
        print("\nConnection strengthened. Community enriched. 🌍")

def main():
    print("🌍 Welcome to the Enhanced Ubuntu Image Fetcher")
    print("A secure tool for mindfully collecting images from the web")
    print("Embodying Ubuntu: 'I am because we are' 🤝\n")
    
    # Initialize the fetcher
    fetcher = UbuntuImageFetcher()
    
    # Get input method preference
    print("Choose your input method:")
    print("1. Single URL")
    print("2. Multiple URLs (one per line, empty line to finish)")
    print("3. Load URLs from file")
    
    choice = input("\nEnter your choice (1-3): ").strip()
    
    urls = []
    
    if choice == '1':
        # Single URL mode
        url = input("Please enter the image URL: ").strip()
        if url:
            urls = [url]
    
    elif choice == '2':
        # Multiple URLs mode
        print("\nEnter URLs (one per line, press Enter twice when done):")
        while True:
            url = input("URL: ").strip()
            if not url:
                break
            urls.append(url)
    
    elif choice == '3':
        # File input mode
        filename = input("Enter the filename containing URLs: ").strip()
        try:
            with open(filename, 'r') as f:
                urls = [line.strip() for line in f if line.strip()]
            print(f"📁 Loaded {len(urls)} URLs from {filename}")
        except FileNotFoundError:
            print(f"❌ File '{filename}' not found.")
            return
        except Exception as e:
            print(f"❌ Error reading file: {e}")
            return
    
    else:
        print("❌ Invalid choice. Please run the program again.")
        return
    
    if not urls:
        print("❌ No URLs provided. Ubuntu wisdom: 'Empty hands cannot give.'")
        return
    
    # Download the images
    if len(urls) == 1:
        success, message = fetcher.download_single_image(urls[0])
        print(f"\n{message}")
        if success:
            print(f"📁 Image saved to: {fetcher.base_dir.absolute()}")
            print("\nConnection strengthened. Community enriched. 🌍")
    else:
        fetcher.download_multiple_images(urls)

if __name__ == "__main__":
    main()