#!/usr/bin/env python3

import sys
import json
import shutil
import os # Added for better file existence checks

# --- Start of Modification ---
# Check if at least one filename argument is provided.
# If not, print usage and exit gracefully (exit code 0).
if len(sys.argv) < 1:
    print('Usage: ' + sys.argv[0] + ' file.json+', file=sys.stderr)
    sys.exit(0) # Exit with 0 for success/graceful exit
# --- End of Modification ---

# json.encoder.FLOAT_REPR is not directly used for str conversion in Python 3's json.dumps.
# Floats are typically handled correctly by default, or you'd use a custom default
# function for json.dumps if you needed very specific float formatting.

for fn in sys.argv[1:]:
    # Ensure the file exists before attempting to open it
    if not os.path.exists(fn):
        print(f"Error: File '{fn}' not found. Skipping.", file=sys.stderr)
        continue
    if not os.path.isfile(fn):
        print(f"Error: '{fn}' is not a regular file. Skipping.", file=sys.stderr)
        continue

    fn2 = fn + '~' # Temporary file for atomic write

    try:
        # 1. Open file with explicit encoding. 'utf-8' is standard for JSON.
        with open(fn, 'r', encoding='utf-8') as fd:
            data = json.load(fd) # Load JSON data from file

        # 2. Dump data to a pretty-printed string.
        data2 = json.dumps(data, sort_keys=True, indent=4, separators=(",", ": "))

        # 3. Write to temporary file with explicit encoding.
        with open(fn2, 'w', encoding='utf-8') as fd2:
            fd2.write(data2 + '\n') # Ensure a newline at the end of the file

        # 4. Atomically replace the original file
        shutil.move(fn2, fn)
        print(f"Successfully formatted '{fn}'", file=sys.stderr)

    except json.JSONDecodeError as e: # Catch specific JSON decoding errors in Python 3
        print(f"Error processing '{fn}': JSON decoding failed - {e}", file=sys.stderr)
        # We continue the loop here to process other files, but the overall behavior
        # could be changed to sys.exit(1) if *any* failure should halt.
    except IOError as e: # Catch file I/O errors
        print(f"Error processing '{fn}': File I/O failed - {e}", file=sys.stderr)
    except Exception as e: # Catch any other unexpected errors
        print(f"An unexpected error occurred while processing '{fn}': {e}", file=sys.stderr)
    finally:
        # Clean up temporary file if it exists and an error occurred before move
        if os.path.exists(fn2):
            try:
                os.remove(fn2)
            except OSError as e:
                print(f"Warning: Could not remove temporary file '{fn2}': {e}", file=sys.stderr)
