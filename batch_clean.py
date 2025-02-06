import os
import sys
from single_clean import clean_vtt_content

def main():
    # Get input and output folders from user
    input_folder = input("Enter input folder path containing VTT files: ")
    output_folder = input("Enter output folder path for cleaned files: ")

    # Validate input folder exists
    if not os.path.exists(input_folder):
        print("Input folder does not exist!")
        return

    # Create output folder if it doesn't exist
    os.makedirs(output_folder, exist_ok=True)

    # Process all .vtt files
    for filename in os.listdir(input_folder):
        if filename.endswith('.vtt'):
            input_path = os.path.join(input_folder, filename)
            output_path = os.path.join(output_folder, filename)
            
            try:
                # Read input file
                with open(input_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                # Process content using clean_vtt_content
                with open(output_path, 'w', encoding='utf-8') as f:
                    clean_vtt_content(input_path, f)
                
                print(f"Successfully processed: {filename}")
            except Exception as e:
                print(f"Error processing {filename}: {str(e)}")

if __name__ == "__main__":
    main()
