# Ubuntu Image Fetcher 🌍

*"I am because we are"* - Ubuntu Philosophy

A Python toolkit that embodies the Ubuntu philosophy of community and sharing by connecting to the global web community to respectfully fetch and organize shared image resources. This repository includes both basic and advanced implementations to demonstrate progressive skill development.

## 🎯 Purpose

This toolkit demonstrates the Ubuntu principles through code:
- **Community**: Connects to the wider web community
- **Respect**: Handles errors gracefully and implements security measures
- **Sharing**: Organizes fetched images for later sharing
- **Practicality**: Creates tools that serve real needs

## 📦 Repository Contents

This repository contains two implementations:

### 🚀 **Basic Version** (`ubuntu_image_fetcher.py`)
Perfect for learning fundamentals and meeting core assignment requirements.

**Features:**
- 🌐 Downloads single images from URLs
- 📁 Automatically creates organized storage directory
- 🛡️ Basic error handling for network issues
- 🏷️ Smart filename extraction from URLs
- ⏱️ Built-in timeout protection (10 seconds)
- 💾 Saves images in proper binary format

### ⚡ **Enhanced Version** (`ubuntu_image_fetcher_enhanced.py`)
Production-ready solution addressing all challenge requirements with advanced security features.

**Features:**
- 🔢 **Multiple URL Support**: Download single images, multiple URLs via input, or load from files
- 🛡️ **Advanced Security**: URL validation, content-type checking, file size limits, filename sanitization
- 🔄 **Duplicate Prevention**: SHA-256 hash-based duplicate detection with metadata tracking
- 📋 **Header Validation**: Comprehensive HTTP header analysis (Content-Type, Content-Length, Content-Disposition)
- 📊 **Progress Reporting**: Batch download progress and detailed summary statistics
- 💾 **Persistent Metadata**: JSON-based tracking of all downloaded images
- 🏗️ **Object-Oriented Design**: Professional class-based architecture

## 📋 Requirements

### System Requirements
- Python 3.6 or higher
- Internet connection

### Python Dependencies
```bash
pip install requests
```

**Note**: All other modules (`os`, `urllib.parse`, `hashlib`, `json`, `pathlib`, etc.) are built-in Python modules.

## 🚀 Installation

1. **Clone this repository**:
   ```bash
   git clone <repository-url>
   cd ubuntu-image-fetcher
   ```

2. **Install dependencies**:
   ```bash
   pip install requests
   ```

3. **Choose your version and run**:
   ```bash
   # Basic version
   python ubuntu_image_fetcher.py
   
   # Enhanced version
   python ubuntu_image_fetcher_enhanced.py
   ```

## 💻 Usage

### Basic Version Usage

Simple, straightforward image downloading:

```bash
python ubuntu_image_fetcher.py
```

**Example Session:**
```
Welcome to the Ubuntu Image Fetcher
A tool for mindfully collecting images from the web

Please enter the image URL: https://example.com/ubuntu-wallpaper.jpg
✓ Successfully fetched: ubuntu-wallpaper.jpg
✓ Image saved to Fetched_Images/ubuntu-wallpaper.jpg

Connection strengthened. Community enriched.
```

### Enhanced Version Usage

Multiple input methods and advanced features:

```bash
python ubuntu_image_fetcher_enhanced.py
```

**Example Session:**
```
🌍 Welcome to the Enhanced Ubuntu Image Fetcher
A secure tool for mindfully collecting images from the web
Embodying Ubuntu: 'I am because we are' 🤝

Choose your input method:
1. Single URL
2. Multiple URLs (one per line, empty line to finish)
3. Load URLs from file

Enter your choice (1-3): 2

Enter URLs (one per line, press Enter twice when done):
URL: https://example.com/image1.jpg
URL: https://example.com/image2.png
URL: 

🚀 Starting download of 2 images...
============================================================

📸 Image 1/2
🔄 Processing: https://example.com/image1.jpg
🔍 Checking resource headers...
⬇️  Downloading image content...
   ✅ Successfully saved: image1.jpg (245760 bytes)

📸 Image 2/2
🔄 Processing: https://example.com/image2.png
🔍 Checking resource headers...
⬇️  Downloading image content...
   🔄 Duplicate detected: Already saved as image2.png on 2024-12-07 10:30:45

============================================================
📊 DOWNLOAD SUMMARY
✅ Successful downloads: 1
🔄 Duplicates skipped: 1
❌ Failed downloads: 0
📁 Images saved to: /path/to/Fetched_Images

Connection strengthened. Community enriched. 🌍
```

## 📁 File Structure

```
ubuntu-image-fetcher/
├── README.md
├── ubuntu_image_fetcher.py          # Basic version
├── ubuntu_image_fetcher_enhanced.py # Enhanced version
├── requirements.txt                 # Dependencies
├── example_urls.txt                 # Sample URL list for testing
└── Fetched_Images/                  # Created when running either version
    ├── download_metadata.json       # Enhanced version metadata
    ├── ubuntu-wallpaper.jpg
    ├── nature-photo.png
    └── downloaded_image.jpg
```

## 🔧 Technical Implementation

### Basic Version Architecture

```python
# Simple procedural approach
def main():
    # 1. Get user input
    # 2. Create directory
    # 3. Fetch image
    # 4. Save file
    # 5. Handle errors
```

**Key Learning Concepts:**
- HTTP requests with `requests` library
- File I/O in binary mode
- Basic error handling
- URL parsing
- Cross-platform path handling

### Enhanced Version Architecture

```python
class UbuntuImageFetcher:
    # Object-oriented design with comprehensive features
    def __init__(self):
        # Initialize security settings and metadata
    
    def is_safe_url(self):         # Security validation
    def validate_headers(self):     # HTTP header analysis
    def calculate_hash(self):       # Duplicate detection
    def download_single(self):      # Core download logic
    def download_multiple(self):    # Batch processing
```

**Advanced Learning Concepts:**
- Object-oriented programming
- Type hints and professional Python
- Security best practices
- Content validation
- Metadata management
- Batch processing
- Progress reporting

## 🛡️ Security Features (Enhanced Version)

### URL Validation
- Blocks internal/local addresses (127.0.0.1, localhost, 192.168.x.x)
- Only allows HTTP/HTTPS schemes
- Prevents extremely long URLs (potential attack vectors)

### Content Security
- **MIME Type Validation**: Only downloads actual image files
- **File Size Limits**: 50MB maximum to prevent storage exhaustion
- **Content Streaming**: Memory-efficient handling of large files

### Filename Security
- **Sanitization**: Removes dangerous characters and directory traversal attempts
- **Extension Validation**: Enforces safe image extensions only
- **Length Limits**: Prevents excessively long filenames

### Header Analysis
- **Content-Type**: Validates actual image content
- **Content-Length**: Pre-download size checking
- **Content-Disposition**: Proper filename extraction
- **HEAD Requests**: Check headers before downloading content

## 🔄 Duplicate Prevention (Enhanced Version)

- **SHA-256 Hashing**: Content-based duplicate detection
- **Metadata Persistence**: JSON database of downloaded images
- **Smart Reporting**: Clear feedback on duplicate attempts
- **Cross-Session Memory**: Remembers downloads between runs

```json
{
  "sha256_hash": {
    "filename": "image.jpg",
    "url": "https://example.com/image.jpg",
    "date": "2024-12-07 10:30:45",
    "size": 245760,
    "content_type": "image/jpeg"
  }
}
```

## 🚨 Error Handling

Both versions include comprehensive error handling:

### Common Network Errors
- Connection timeouts
- DNS resolution failures
- Server unavailability
- HTTP status errors (404, 500, etc.)

### Enhanced Version Additional Handling
- **Security Validation Errors**: Unsafe URLs, invalid content types
- **File System Errors**: Permission issues, disk space problems
- **Content Validation Errors**: Oversized files, invalid formats

### Example Error Messages

**Basic Version:**
```
✗ Connection error: HTTPSConnectionPool(host='nonexistent.com', port=443): Max retries exceeded
✗ An error occurred: [Errno 2] No such file or directory
```

**Enhanced Version:**
```
❌ URL Safety Check Failed: Potentially unsafe internal/local address: 127.0.0.1
❌ Header Validation Failed: Unsupported content type: text/html. Expected image type.
❌ File too large: 52428800 bytes (max: 52428800)
🔄 Duplicate detected: Already saved as image.jpg on 2024-12-07 10:30:45
```

## 🎓 Educational Progression

### Basic Version Learning Outcomes
- **HTTP Requests**: Understanding web communication
- **File Operations**: Reading and writing binary data
- **Error Handling**: Graceful failure management
- **URL Parsing**: Breaking down web addresses
- **User Interaction**: Console input/output

### Enhanced Version Learning Outcomes
- **Object-Oriented Design**: Classes, methods, encapsulation
- **Security Programming**: Input validation, sanitization
- **Data Persistence**: JSON storage and retrieval
- **Content Validation**: MIME types, headers analysis
- **Professional Python**: Type hints, documentation
- **Batch Processing**: Handling multiple operations
- **Progress Reporting**: User experience design

## 🛠️ Customization Guide

### Basic Version Modifications

```python
# Change timeout
response = requests.get(url, timeout=30)  # Default: 10 seconds

# Change directory name
os.makedirs("My_Images", exist_ok=True)  # Default: "Fetched_Images"

# Modify default filename
if not filename:
    filename = "my_image.png"  # Default: "downloaded_image.jpg"
```

### Enhanced Version Configuration

```python
class UbuntuImageFetcher:
    def __init__(self, base_dir: str = "Fetched_Images"):
        # Modify these settings:
        self.max_file_size = 100 * 1024 * 1024  # Change to 100MB
        self.timeout = 60  # Change to 60 seconds
        self.allowed_mime_types.add('image/svg+xml')  # Add SVG support
```

## 🧪 Testing

### Sample URLs for Testing

Create `example_urls.txt`:
```
https://httpbin.org/image/jpeg
https://httpbin.org/image/png
https://httpbin.org/image/webp
```

### Test Scenarios

**Basic Version Tests:**
- Valid image URL
- Invalid URL
- Network timeout
- Large file download

**Enhanced Version Tests:**
- Multiple URL input
- Duplicate detection
- Security validation
- File loading from text file
- Various image formats

## 🐛 Troubleshooting

### Installation Issues

**Issue**: `ModuleNotFoundError: No module named 'requests'`
**Solution**: 
```bash
pip install requests
# or
pip install -r requirements.txt
```

### Permission Issues

**Issue**: Permission denied when creating directory
**Solution**: Run from a writable location or use:
```bash
sudo python ubuntu_image_fetcher.py  # Linux/Mac
# Or run as administrator on Windows
```

### Network Issues

**Issue**: SSL certificate errors
**Solution**: 
```python
# Add to requests.get() call
response = requests.get(url, timeout=10, verify=False)  # Not recommended for production
```

### Enhanced Version Specific Issues

**Issue**: JSON metadata corruption
**Solution**: Delete `Fetched_Images/download_metadata.json` to reset

**Issue**: File size limits too restrictive
**Solution**: Modify `max_file_size` in the class initialization

## 📚 Learning Resources

### For Basic Version
- [Requests Documentation](https://docs.python-requests.org/)
- [Python File I/O Guide](https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files)
- [URL Parsing in Python](https://docs.python.org/3/library/urllib.parse.html)
- [Error Handling Best Practices](https://docs.python.org/3/tutorial/errors.html)

### For Enhanced Version
- [Python Classes Tutorial](https://docs.python.org/3/tutorial/classes.html)
- [Type Hints Guide](https://docs.python.org/3/library/typing.html)
- [JSON Handling](https://docs.python.org/3/library/json.html)
- [Pathlib Modern Path Handling](https://docs.python.org/3/library/pathlib.html)
- [Hashlib for Cryptographic Hashing](https://docs.python.org/3/library/hashlib.html)
- [Security Best Practices](https://owasp.org/www-project-top-ten/)

## 🌟 Ubuntu Philosophy in Code

Both versions embody Ubuntu principles, with increasing sophistication:

### Basic Version Ubuntu Implementation
> *"A person is a person through other persons"*

- **Community**: Simple connection to shared web resources
- **Respect**: Graceful error handling respects users and servers
- **Sharing**: Organized storage for future sharing
- **Practicality**: Solves the fundamental need of image collection

### Enhanced Version Ubuntu Implementation
> *"I am because we are"*

- **Community**: Robust connection to global community with multiple access methods
- **Respect**: Deep respect through security measures protecting all parties
- **Sharing**: Advanced organization with metadata for community benefit
- **Practicality**: Production-ready solution for real-world challenges

## 🎯 Assignment Guidance

### For Basic Requirements
Use `ubuntu_image_fetcher.py` - it meets all core assignment criteria:
- ✅ Uses requests library
- ✅ Handles HTTP errors appropriately
- ✅ Creates directory with `exist_ok=True`
- ✅ Extracts filenames or generates defaults
- ✅ Saves in binary mode
- ✅ Graceful error handling

### For Challenge Questions
Use `ubuntu_image_fetcher_enhanced.py` - it addresses all challenges:
- ✅ **Challenge 1**: Multiple URL handling with three input methods
- ✅ **Challenge 2**: Comprehensive security precautions
- ✅ **Challenge 3**: SHA-256 based duplicate prevention
- ✅ **Challenge 4**: Extensive HTTP header validation

### For Excellence
Submit both versions with explanation of progression from basic to advanced implementation.

## 📄 License

This project is created for educational purposes. Feel free to use, modify, and share in the spirit of Ubuntu - community and togetherness.

---

*Connection strengthened. Community enriched.* 🤝

**Ubuntu Wisdom**: *"If you want to go fast, go alone. If you want to go far, go together."* - This repository provides both individual learning (basic version) and community-ready tools (enhanced version).