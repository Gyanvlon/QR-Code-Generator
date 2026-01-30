"""
QR Code Generator Application
Created by: Gyanvlon
Date: 2026-01-26
Description: A simple QR code generator that creates QR codes from URL inputs and saves them as PNG images.
"""

import qrcode
import os
from datetime import datetime


def generate_qr_code(url, filename=None):
    """
    Generate a QR code from a given URL
    Args:
        url (str): The URL to encode in the QR code
        filename (str, optional): Custom filename for the QR code image
    Returns:
        str: Path to the generated QR code image
    """
    try:
        # Create QR code instance with configuration
        qr = qrcode.QRCode(
            version=1,  # Controls the size of the QR code
            error_correction=qrcode.constants.ERROR_CORRECT_L,  # Error correction level
            box_size=10,  # Size of each box in pixels
            border=4,  # Border size (minimum is 4)
        )
        
        # Add data to the QR code
        qr.add_data(url)
        qr.make(fit=True)
        
        # Create an image from the QR code
        img = qr.make_image(fill_color="black", back_color="white")
        
        # Generate filename if not provided
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"qr_code_{timestamp}.png"
        
        # Ensure the filename has .png extension
        if not filename.endswith('.png'):
            filename += '.png'
        
        # Save the QR code image
        img.save(filename)
        
        print(f"QR code generated successfully!")
        print(f"Saved as: {filename}")
        
        return filename
        
    except Exception as e:
        print(f"Error generating QR code: {str(e)}")
        return None


def validate_url(url):
    """
    Basic URL validation
    
    Args:
        url (str): URL to validate
    
    Returns:
        bool: True if valid, False otherwise
    """
    # Basic validation - check if URL starts with http:// or https://
    if url.startswith('http://') or url.startswith('https://'):
        return True
    elif '.' in url:  # Allow URLs without protocol
        return True
    else:
        return False


def main():
    """
    Main function to run the QR code generator application
    """
    print("=" * 60)
    print("QR CODE GENERATOR - BIOX SYSTEMS".center(60))
    print("=" * 60)
    print()
    
    while True:
        # Get URL input from user
        url = input("Enter the URL to generate QR code (or 'quit' to exit): ").strip()
        
        # Check if user wants to exit
        if url.lower() in ['quit', 'exit', 'q']:
            print("\nThank you for using QR Code Generator!")
            break
        
        # Validate URL
        if not url:
            print("Error: URL cannot be empty. Please try again.\n")
            continue
        
        if not validate_url(url):
            print("Warning: URL format may be invalid. Adding 'https://' prefix...")
            url = 'https://' + url
        
        # Ask for custom filename (optional)
        custom_filename = input("Enter custom filename (press Enter to use default): ").strip()
        
        # Generate QR code
        print("\nGenerating QR code...")
        if custom_filename:
            result = generate_qr_code(url, custom_filename)
        else:
            result = generate_qr_code(url)
        
        if result:
            print(f"QR code contains: {url}")
            print()
        
        # Ask if user wants to generate another QR code
        another = input("Generate another QR code? (yes/no): ").strip().lower()
        if another not in ['yes', 'y']:
            print("\nThank you for using QR Code Generator!")
            break
        print()


if __name__ == "__main__":
    main()