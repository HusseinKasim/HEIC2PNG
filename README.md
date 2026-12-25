# HEIC2PNG
A Python utility that recursively converts HEIC images into PNG format while preserving the original directory structure.

## Features
- **HEIC to PNG conversion:** Converts `.heic` images into `.png` format.
- **Recursive directory traversal:** Searches through the input directory and all its subdirectories.
- **Directory structure preservation:** Recreates the original folder structure in the output directory.
- **Automatic directory creation:** Creates output subdirectories when necessary.
- **Recycle bin integration:** Moves original HEIC files to the recycle bin after successful conversion instead of permanently deleting them.
- **Error handling:** Reports conversion failures with the name of the affected image.

## Requirements
- Python 3.8+
- Pillow
- pillow-heif
- Send2Trash

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/HusseinKasim/heic2png.git
   cd heic2png
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Usage
Import `convert_img` from the library and provide the input and output directory paths.
The function accepts both Python strings (`str`) and `pathlib.Path` objects.
### Using string paths

```python
from heic2png import convert_img

input_path = "C:/Users/John/Desktop/Photos"
output_path = "C:/Users/John/Desktop/Converted"

convert_img(input_path, output_path)
```

### Using pathlib.Path
```python
from pathlib import Path
from heic2png import convert_img

input_path = Path("Desktop/Photos")
output_path = Path("Desktop/Converted")

convert_img(input_path, output_path)
```

**Note:** Relative paths are resolved from the current user's home directory using `Path.home()`. Absolute paths can also be provided directly.

## Example
**Input directory:**

```text
Photos/
├── image1.heic
├── image2.heic
└── Vacation/
    ├── image3.heic
    └── image4.heic
```

**Output directory:**

```text
Converted/
├── image1.png
├── image2.png
└── Vacation/
    ├── image3.png
    └── image4.png
```

After successful conversion, the original HEIC files are moved to the recycle bin.

## Dependencies
| Package | Purpose |
|---|---|
| Pillow | Image processing and PNG conversion |
| pillow-heif | HEIC image format support |
| Send2Trash | Moving original files to the recycle bin |
| pathlib | Filesystem navigation and path handling |

## License
MIT
