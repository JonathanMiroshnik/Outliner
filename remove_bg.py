#!/usr/bin/env python3
"""
Background removal script using rembg with CPU.
Removes background from an image and saves the result.
"""

import os
import sys
from pathlib import Path
from PIL import Image
from rembg import remove

def remove_background(input_path, output_path=None):
    """
    Remove background from an image using rembg.
    
    Args:
        input_path (str): Path to input image
        output_path (str, optional): Path to save output image. 
                                     If None, adds '_nobg.png' suffix to input filename.
    
    Returns:
        str: Path to saved output image
    """
    # Validate input file exists
    if not os.path.exists(input_path):
        raise FileNotFoundError(f"Input file not found: {input_path}")
    
    # Set default output path if not provided
    if output_path is None:
        input_path_obj = Path(input_path)
        output_path = str(input_path_obj.parent / f"{input_path_obj.stem}_nobg.png")
    
    print(f"Processing: {input_path}")
    print(f"Output will be saved to: {output_path}")
    
    # Open and process the image
    try:
        # Read the input image
        with open(input_path, 'rb') as f:
            input_data = f.read()
        
        # Remove background (rembg automatically uses CPU if no GPU available)
        print("Removing background...")
        output_data = remove(input_data)
        
        # Save the result
        with open(output_path, 'wb') as f:
            f.write(output_data)
        
        print(f"Successfully saved background-removed image to: {output_path}")
        
        # Verify the output file was created
        if os.path.exists(output_path):
            output_size = os.path.getsize(output_path)
            print(f"Output file size: {output_size} bytes")
            
            # Try to open and display image info
            try:
                img = Image.open(output_path)
                print(f"Output image dimensions: {img.size[0]}x{img.size[1]}")
                print(f"Output image format: {img.format}")
                img.close()
            except Exception as e:
                print(f"Note: Could not read output image metadata: {e}")
        
        return output_path
        
    except Exception as e:
        print(f"Error processing image: {e}")
        raise

def main():
    """Main function to handle command line arguments."""
    # Default input file
    default_input = "here2.jpg"
    
    # Check if input file exists
    if not os.path.exists(default_input):
        print(f"Default input file '{default_input}' not found in current directory.")
        print("Please provide an input image path as an argument.")
        print(f"Current directory: {os.getcwd()}")
        
        # List image files in current directory
        image_extensions = {'.jpg', '.jpeg', '.png', '.bmp', '.gif', '.tiff', '.webp'}
        image_files = [f for f in os.listdir('.') 
                      if os.path.isfile(f) and Path(f).suffix.lower() in image_extensions]
        
        if image_files:
            print(f"Available image files: {', '.join(image_files)}")
        
        if len(sys.argv) > 1:
            input_file = sys.argv[1]
        else:
            sys.exit(1)
    else:
        input_file = default_input
    
    # Use command line argument if provided
    if len(sys.argv) > 1:
        input_file = sys.argv[1]
    
    # Process the image
    try:
        output_file = remove_background(input_file)
        print("\nBackground removal completed successfully!")
        print(f"Input: {input_file}")
        print(f"Output: {output_file}")
    except Exception as e:
        print(f"\nFailed to process image: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()