# QR Code Generator - Biox Systems

## Description
A Python-based QR code generator application that creates QR codes from URL inputs. This application is designed to be simple, efficient, and user-friendly.

## Features
- Generate QR codes from any URL
- Automatic URL validation
- Custom filename support
- Timestamped default filenames
- Interactive command-line interface
- Error handling and user feedback

## Technical Requirements

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Installation

1. Install Python
   - Download from [python.org](https://www.python.org/downloads/)
   - Verify installation: `python --version`

2. Install Required Libraries
   pip install qrcode[pil]


3. Install IDE (Optional but Recommended)
   - Visual Studio Code: [Download](https://code.visualstudio.com/)

## Setup Instructions

1. Clone this repository:
   git clone https://github.com/Gyanvlon/QR-Code-Generator
   cd qr-code-generator


2. Install dependencies:
   pip install -r requirements.txt


3. Run the application:
   python qr_code_generator.py


## Usage
1. Run the application
2. Enter a URL when prompted
3. (Optional) Provide a custom filename
4. QR code will be generated and saved in the current directory
5. Scan the QR code with any QR code reader

### Example

Enter the URL to generate QR code: https://www.biox-systems.com
Enter custom filename (press Enter to use default): biox_website

## Project Structure

qr-code-generator/
│
├── qr_code_generator.py    # Main application file
├── requirements.txt         # Python dependencies
├── README.md               # Project documentation
└── manifest.json           # Application manifest



## Dependencies
- `qrcode`: QR code generation library
- `Pillow (PIL)`: Image processing library


## Author
Gyanvlon

## Date
Feb 1, 2026

