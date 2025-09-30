#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys, os, glob

header_path = "src/task_modules.hrl"
task_modules_path = "src/modules/*.erl"
ignore_files = ['kt_compactor_worker', 'kt_skel']

def fname(path: str) -> str:
    """
    Extracts the base filename without the path and extension.
    e.g., "src/modules/my_module.erl" -> "my_module"
    """
    # os.path.basename returns 'my_module.erl'
    # os.path.splitext separates the name and the extension
    name, ext = os.path.splitext(os.path.basename(path))
    return name

def generate_header_file():
    """
    Parses Erlang module files and generates a task_modules.hrl header file.
    """
    # 1. Gather and Filter Keys
    # Use glob.glob to find all matching files
    all_keys = [fname(path) for path in glob.glob(task_modules_path)]

    # Filter out files in the ignore_files list
    keys = [key for key in all_keys if key not in ignore_files]

    # Sort the resulting list of module names
    keys.sort()

    if not keys:
        print(f"Warning: No module files found in {task_modules_path} or all files were ignored.")
        return

    # 2. Extract Names for Header Definition
    file_name = fname(header_path)
    header_name = file_name.upper() # TASK_MODULES

    # 3. Open File and Write Content
    # Using 'utf-8' encoding for safety, though not strictly necessary for this content
    with open(header_path, 'w', encoding='utf-8') as header_file:

        # Split keys into first element and the rest
        first_key, rest_keys = keys[0], keys[1:]

        # Start header guard
        header_file.write(f"-ifndef({header_name}_HRL).\n")
        header_file.write(f"-define({header_name}_HRL, 'true').\n\n")

        # Start the TASKS list definition
        header_file.write(f"-define(TASKS, ['{first_key}'\n")

        # Write the rest of the keys, maintaining the Erlang list format
        for k in rest_keys:
            # Note: We use 4 spaces and 13 spaces inside the string to match the original indentation
            header_file.write(f"             ,'{k}'\n")

        # Close the TASKS list definition
        header_file.write("             ]).\n\n")

        # End header guard
        header_file.write("-endif.\n")

    print(f"Successfully generated header file: {header_path}")

if __name__ == "__main__":
    generate_header_file()
