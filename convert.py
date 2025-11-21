import os
import nibabel as nib
import numpy as np
from PIL import Image

def nifti_to_jpg_folder():
    # Ask user for folder path
    input_folder = input("Enter the path to the folder containing NIfTI files: ").strip()

    if not os.path.isdir(input_folder):
        print("❌ Error: The provided path is not a valid directory.")
        return

    output_folder = "output_jpg"
    os.makedirs(output_folder, exist_ok=True)

    # Loop through all files in the folder
    for file in os.listdir(input_folder):
        if file.endswith(".nii") or file.endswith(".nii.gz"):

            nifti_path = os.path.join(input_folder, file)
            print(f"Processing: {nifti_path}")

            # Load NIfTI file
            img = nib.load(nifti_path)
            data = img.get_fdata()

            # Make subfolder for each volume
            volume_name = os.path.splitext(os.path.splitext(file)[0])[0]
            volume_out = os.path.join(output_folder, volume_name)
            os.makedirs(volume_out, exist_ok=True)

            # Loop through slices along the Z-axis
            for i in range(data.shape[2]):
                slice_img = data[:, :, i]

                # Normalize to 0–255
                slice_norm = (slice_img - np.min(slice_img)) / (np.max(slice_img) - np.min(slice_img))
                slice_norm = (slice_norm * 255).astype(np.uint8)

                # Convert to JPG
                img_pil = Image.fromarray(slice_norm)
                img_pil.save(os.path.join(volume_out, f"slice_{i:03d}.jpg"), "JPEG")

            print(f"Saved JPG slices to: {volume_out}\n")

    print("🎉 Conversion complete!")


# Run the function
nifti_to_jpg_folder()
