# Batch Single Clean Youtube VTT

Tool to clean and remove duplicate lines from YouTube auto-generated subtitles
(.vtt files).

## Features

- Remove duplicate lines from YouTube auto-generated subtitle files (.vtt)
- Support single file or batch processing
- UTF-8 encoding support

## Usage

### Single File Cleaning (single_clean.py)

Process a single VTT file:

1. Run the cleaner:

```bash
python single_clean.py
```

2. When prompted:
   - Enter the input VTT file path
   - Enter the output file path

Example:

```bash
Enter input VTT file path: C:\MyVideos\my_video.vtt
Enter output file path: C:\MyVideos\my_video_clean.vtt
```

### Batch Processing (batch_clean.py)

Process multiple VTT files at once:

1. Run the batch processor:

```bash
python batch_clean.py
```

2. When prompted:
   - Enter the input folder path containing your .vtt files
   - Enter the output folder path where cleaned files will be saved

Example:

```bash
Enter input folder path containing VTT files: C:\MyVideos\Subtitles
Enter output folder path for cleaned files: C:\MyVideos\Cleaned
```

## Notes

- Input files must be in .vtt format
- The output folder will be created if it doesn't exist
- Files will maintain their original names in the output folder
- Any errors during processing will be displayed but won't stop the batch
  process

## Acknowledgments

Special thanks to David Cortes Ortuño for the inspiration from his
[VTT cleaner script](https://gist.github.com/davidcortesortuno/64723e4262889f592def55c1927db651).
