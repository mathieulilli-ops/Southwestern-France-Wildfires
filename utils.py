# Author: Mathieu Lilli and ChatGPT (ChatGPT was asked to
# centralize reusable dataset download and file management
# functions to avoid code duplication across the project notebooks).

from pathlib import Path
import requests


DATA_URL = (
    "https://raw.githubusercontent.com/mathieulilli-ops/"
    "Southwestern-France-Wildfires/main/data/processed/"
)


def download_file(url, file_path, timeout=60):
    """Download a file if it is not already available locally."""

    file_path = Path(file_path)
    file_path.parent.mkdir(parents=True, exist_ok=True)

    if not file_path.exists():
        with requests.get(url, stream=True, timeout=timeout) as response:
            response.raise_for_status()

            with file_path.open("wb") as file:
                for chunk in response.iter_content(chunk_size=1024 * 1024):
                    if chunk:
                        file.write(chunk)

    return file_path


def get_processed_dataset(filename):
    """Return the local path of a processed project dataset."""

    file_path = Path("data/processed") / filename

    return download_file(DATA_URL + filename, file_path)
