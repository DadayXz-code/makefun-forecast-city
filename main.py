"""Write one funny weather forecast for the fictional city of Upfall.

The forecast is a single line, at most 120 characters, written to
``entry.txt`` inside the output directory named by MAKEFUN_OUTPUT_DIR
(default ``/output``). Only that directory is written to; nothing is
written next to this script. The output is fully deterministic.
"""

import os
import shutil

FORECAST = (
    "Today in Upfall, rain falls upward; "
    "residents are advised to wear umbrellas on their feet."
)


def main():
    if not 1 <= len(FORECAST) <= 120:
        raise ValueError("forecast must be 1-120 characters, got %d" % len(FORECAST))
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isdir(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(FORECAST)


if __name__ == "__main__":
    main()
