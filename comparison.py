# Import required libraries
import pandas as pd
import os

# Configure base folder containing paltform folders
base_folder = "./"
platform_folders = ["OriginalImages", "Facebook", "Instagram", "WhatsApp"]

# Parse metadata text file generated using ExifTool
def parse_metadata(file_path):
    metadata = {}
    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if ':' in line:
                key, value = line.split(":", 1)
                metadata[key.strip()] = value.strip()
    return metadata

# Read all original metadata
original_folder = os.path.join(base_folder, platform_folders[0])
original_files = [f for f in os.listdir(original_folder) if f.endswith(".txt")]

for og_file in original_files:
    image_name = og_file.replace("_metadata.txt", "")

    metadata_dict = {}

    og_path = os.path.join(original_folder, og_file)
    original_meta = parse_metadata(og_path)

    for key, value in original_meta.items():
        metadata_dict[key] = {"OriginalMetadata": value}

    # Compare againist Facebook, Instagram, WhatsApp folders
    for platform in platform_folders[1:]:
        platform_folder = os.path.join(base_folder, platform)
        platform_file = os.path.join(platform_folder, f"{image_name}_{platform}.txt")

        if not os.path.exists(platform_file):
            print(f"{platform_file} not found, skipping")
            continue

        platform_meta = parse_metadata(platform_file)

        for key in metadata_dict.keys():
            feature_value = platform_meta.get(key, "Not Present")
            metadata_dict[key][platform] = feature_value

    # Ensuring all platform columns appear in final CSV
    for key in metadata_dict.keys():
        for platform in platform_folders[1:]:
            if platform not in metadata_dict[key]:
                metadata_dict[key][platform] = "Not Present"

    # Convert to dataframe and export
    df = pd.DataFrame.from_dict(metadata_dict, orient="index")
    df.reset_index(inplace=True)
    df.rename(columns={"index": "Feature"}, inplace=True)

    # Ouput files
    output_file = f"{image_name}_comparison.csv"
    df.to_csv(output_file, index=False)
    print(f"Saved CSV for {image_name}: {output_file}")

    vis_df = df.copy()