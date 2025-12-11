# Impact of Social Media Platforms on Image Metadata

The objective of the project is to analyze how social media platforms alter, remove, or preserve image metadata. The project compares the original metadata against metadata extracted from Facebook, Instagram, and WhatsApp after images are uploaded and re-downloaded.

# Dataset Structure

The base folder includes four subfolders:
- FinalProject
  - OriginalImages
    - Image1_metadata.txt
    - Image2_metadata.txt
  - Facebook
    - Image1_facebook.txt
    - Image2_facebook.txt
  - Instagram
    - Image1_instagram.txt
    - Image2_instagram.txt
  - WhatsApp
    - Image1_whatsapp.txt
    - Image2_whatsapp.txt
  - comparison.py
  - Image1_comparison.csv (output file)
  - Image2_comparison.csv (output file)

# How to Run the Script

1. Move into the project folder
    
Open the project folder in the VScode or using terminal.

Mac/Linux:
```
cd ~/Documents/FinalProject
```
2. Software requirements
- Python version: Python 3.8 or higher versions
- Required Libraries: pandas
- ExifTool: All .txt files are already provided but to generate, install ExifTool

3. Run the script

Make sure the comparison.py is in the project folder along with other platform folders. Execute the following command in terminal:
```
python comparison.py
```
4. Output files

For each image a csv file will be generated:
    
    `Image1_comparison.csv`
    `Image2_comparison.csv`

Each csv file contains four columns: Feature, OriginalMetadata, Facebook, Instagram, WhatsApp.

# How Metadata Comparison Works

1. The script reads the original metadata from Image 1 and Image 2.
2. It loads metadata from each platform.
3. For every metadata field:
    - If platform has the same value or reconstructed, it is written directly.
    - If platform is missing field, it states "Not Present"
4. Results stored in CSV for futher forensic review.
