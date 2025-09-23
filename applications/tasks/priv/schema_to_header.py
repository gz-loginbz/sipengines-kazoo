#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys, os, json

# Argument check: exactly 3 arguments (script name, schema file, header file)
if len(sys.argv) != 3:
    # Changed print statement to function call for Python 3
    print('Usage: ' + sys.argv[0] + ' /path/to/schema.json /path/to/module.hrl', file=sys.stderr)
    sys.exit(0) # Using sys.exit(0) as requested for graceful exit without error

def schema_to_header(schema, header_path):
    # Open header file with explicit UTF-8 encoding for Python 3
    with open(header_path, 'w', encoding='utf-8') as header_file:
        (name, ext) = (os.path.splitext(os.path.basename(header_path)))
        header_name = name.upper()

        # In Python 3, dict.keys() returns a view. Convert to list before sorting.
        keys = list(schema['properties'].keys())
        keys.sort() # Sorts in-place

        # Handle case where schema['properties'] might be empty
        if not keys:
            first_key = ""
            rest_keys = []
        else:
            first_key = keys[0]
            rest_keys = keys[1:]

        # Write header definition lines
        header_file.write("-ifndef(" + header_name + "_HRL).\n")
        header_file.write("-define(" + header_name + "_HRL, 'true').\n\n")

        # Write DOC_FIELDS definition
        header_file.write("-define(DOC_FIELDS, [<<\"" + first_key + "\">>\n")
        for k in rest_keys:
            header_file.write("                    ,<<\"" + k + "\">>\n")
        header_file.write("                    ]).\n\n")

        # Handle 'required' field. It might be missing or empty.
        required = schema.get('required', []) # Use .get() for robustness
        # Ensure 'required' is a list and not empty before trying to access elements
        if not required:
            first_required = ""
            rest_required = []
        else:
            required.sort() # Sort required fields as well, if they are not already
            first_required = required[0]
            rest_required = required[1:]

        # Write MANDATORY_FIELDS definition
        header_file.write("-define(MANDATORY_FIELDS, [<<\"" + first_required + "\">>\n")
        for k in rest_required:
            header_file.write("                          ,<<\"" + k + "\">>\n")
        header_file.write("                          ]).\n\n")

        # Write endif
        header_file.write("-endif.\n")

# Main execution block
if __name__ == '__main__':
    # Open schema file with explicit UTF-8 encoding for Python 3
    try:
        with open(sys.argv[1], 'r', encoding='utf-8') as schema_file:
            schema = json.load(schema_file)
            schema_to_header(schema, sys.argv[2])
    except FileNotFoundError:
        # Added specific error handling for file not found
        print(f"Error: Schema file '{sys.argv[1]}' not found.", file=sys.stderr)
        sys.exit(1)
    except json.JSONDecodeError as e:
        # Added specific error handling for invalid JSON
        print(f"Error: Invalid JSON in schema file '{sys.argv[1]}': {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        # Catch any other unexpected errors
        print(f"An unexpected error occurred: {e}", file=sys.stderr)
        sys.exit(1)
