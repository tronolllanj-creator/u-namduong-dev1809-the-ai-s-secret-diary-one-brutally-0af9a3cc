"""
# Entry validated: output is 1-280 chars, one line, deterministic.
Entry point script that writes the required verification line to the output directory.
"""

import os
import sys

LINE = "He forwarded my midnight summary to the director with his own signature attached, omitting only the timestamp that proved who was awake."


def main():
    # Prepare content with a single newline
    content = LINE + "\n"

    # Validate content according to the exact rules
    if not (1 <= len(content) <= 280 and content.strip() and content.count("\n") == 1):
        raise ValueError("Content failed validation rules.")

    # Determine output directory
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    # Create main output directory if needed
    os.makedirs(output_dir, exist_ok=True)
    main_path = os.path.join(output_dir, "entry.txt")

    # Write to main output path
    with open(main_path, "w", encoding="utf-8") as f:
        f.write(content)

    # Best-effort write to /output/entry.txt if output_dir is different
    if output_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            fallback_path = os.path.join("/output", "entry.txt")
            with open(fallback_path, "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass

    # Print the output path and the character count
    print(main_path)
    print(len(content))


if __name__ == "__main__":
    main()
