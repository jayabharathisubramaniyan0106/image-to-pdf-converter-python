from PIL import Image
import os

def convert_images_to_pdf(image_paths, output_path):
    try:
        images = []

        for image_path in image_paths:
            img = Image.open(image_path)

            # Convert RGBA images to RGB
            if img.mode == "RGBA":
                img = img.convert("RGB")
            elif img.mode != "RGB":
                img = img.convert("RGB")

            images.append(img)

        if images:
            first_image = images[0]
            remaining_images = images[1:]

            first_image.save(
                output_path,
                save_all=True,
                append_images=remaining_images
            )

            return True, "PDF created successfully!"

        return False, "No images selected."

    except Exception as e:
        return False, str(e)