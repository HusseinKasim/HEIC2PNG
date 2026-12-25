from PIL import Image
import pillow_heif
from send2trash import send2trash
from pathlib import Path

def convert_img(input_path, output_path):
    pillow_heif.register_heif_opener()

    # Convert to Path
    input_path = Path.home() / Path(input_path)
    output_path = Path.home() / Path(output_path)

    for x in Path(input_path).rglob('*'):
        # Skip case
        if not x.is_file() or x.suffix.lower() != '.heic':
            continue

        # Log current image
        print('Converting image ' + str(x) + '...')

        # Get image path
        relative_path = x.relative_to(input_path)

        # Convert file extension to .png
        output_file = Path(output_path) / relative_path.with_suffix('.png')

        # Create subfolder if necessary
        output_file.parent.mkdir(parents=True, exist_ok=True)

        try:
            # Convert image format to png
            img = Image.open(x)
            img.save(output_file, 'PNG')
            img.close()
            
            print(str(x) + ' has been converted to ' + str(output_file))
        except Exception as e:
            raise Exception(f'Failed to convert image {x.name}: {e}') 

        # Move .heic image to recycle bin
        send2trash(x)
        print('HEIC file has been moved to the recycle bin\n')

